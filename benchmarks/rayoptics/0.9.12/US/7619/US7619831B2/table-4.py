"""Zoom projection lens, 12 elements, 15.91 to 30.75 mm, f/2.29 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d21, d23
    1: (21.61, 34.0, 0.5008734),
    2: (7.39, 46.72, 0.490493),
    3: (1.03, 57.78, 0.4689661),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-12.286, 4.9046e-05, -8.6033e-08, 5.3585e-10, -1.6145e-12, 3.5998e-15),
    16: (-76.171, 4.8315e-05, 2.4385e-08, 2.5682e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (44.02, 2.0, 1.8061),  # 1
        (13.573, 5.2, None),
        (-59.342, 4.33, 1.713),
        (31.127, 9.9, 1.7552),
        (-58.376, 1.92, None),  # 5
        (-15.67, 2.07, 1.8042),
        (-35.199, 0.2, None),
        (313.608, 2.93, 1.58144),
        (-46.397, d9, None),
        (20.936, 5.67, 1.48749),  # 10
        (-159.382, 0.2, None),
        (34.744, 3.97, 1.497),
        (-104.239, 1.98, None),
        (-52.089, 1.2, 1.7859),
        (28.401, 3.26, 1.5425),  # 15
        (-298.344, 4.89, None),
        (-126.919, 1.2, 1.7995),
        (27.944, 5.86, 1.48749),
        (-30.841, 0.2, None),
        (-412.399, 4.14, 1.497),  # 20
        (-29.051, d21, None),
        (0.0, 3.0, 1.48745),
        (0.0, d23, None),  # 23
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
