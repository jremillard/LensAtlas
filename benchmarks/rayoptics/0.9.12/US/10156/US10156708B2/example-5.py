"""Projection zoom lens, 9 elements, 16.9 to 20.28 mm, f/1.6 to 1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d16, d18
    1: (8.722, 1.0, 6.839),
    2: (4.67, 5.42, 6.446),
    3: (1.0, 9.202, 6.329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -4.0696e-06, -1.8924e-08, 0.0, 0.0, 0.0),
    2: (-0.3468, -5.831e-06, -8.4055e-08, 1.1463e-10, -7.2766e-13, 0.0),
    10: (0.303, 0.00014018, -2.1465e-06, 9.8215e-09, 4.2235e-11, -3.0497e-13),
    11: (0.0, 0.00019665, -1.9373e-06, 1.0638e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.262, 2.2, 1.53116),  # 1
        (14.569, 9.773, None),
        (1024.368, 1.8, 1.72916),
        (24.63, 11.149, None),
        (37.661, 2.6, 1.72825),  # 5
        (80.55, d6, None),
        (20.76, 4.5, 1.717),
        (650.554, 10.0, None),
        (0.0, 0.995, None),
        (-25.366, 1.2, 1.83441),  # 10
        (1824.594, 2.556, None),
        (-16.904, 1.1, 1.738),
        (36.723, 6.2, 1.618),
        (-18.257, 0.2, None),
        (88.397, 7.3, 1.497),  # 15
        (-21.338, d16, None),
        (34.964, 4.8, 1.48749),
        (-955.076, d18, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
