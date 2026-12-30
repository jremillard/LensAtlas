"""Projection zoom lens, 12 elements, 5.8 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.29  # no value depends on it

POSITIONS = {  # d22
    1: (3.06,),
    2: (3.03,),
    3: (3.1,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 0.00014213, -6.5842e-07, 2.5622e-09, -7.4638e-12, -1.8508e-15),
    8: (-0.6414, 9.2467e-05, -8.4732e-07, 5.8566e-10, 0.0, 0.0),
    15: (-0.595, -2.6157e-05, -1.095e-07, -3.5277e-11, 0.0, 0.0),
    16: (-1.3452, -4.1759e-06, -8.696e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (38.643, 2.4, 1.91082),  # 1
        (23.151, 7.63, None),
        (31.295, 1.8, 1.816),
        (16.762, 8.0, None),
        (56.489, 2.0, 1.62041),  # 5
        (17.145, 2.0, None),
        (22.999, 3.0, 1.53116),
        (14.719, 24.38, None),
        (88.189, 5.6, 1.59551),
        (-13.469, 1.4, 1.744),  # 10
        (-56.013, 8.0, None),
        (84.722, 3.2, 1.84666),
        (-84.972, 0.71, None),
        (0.0, 15.0, None),
        (-184.909, 3.5, 1.82115),  # 15
        (-17.441, 0.2, None),
        (-27.278, 1.3, 1.84666),
        (15.804, 9.23, 1.497),
        (-15.804, 1.2, 1.7552),
        (-25.773, 0.2, None),  # 20
        (66.036, 9.42, 1.48749),
        (-19.663, d22, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.02, None),  # 24
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
