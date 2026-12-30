"""Zoom lens, 7 elements, 17.6 to 50.01 mm, f/3.56 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.88  # no value depends on it

POSITIONS = {  # d6, d15
    1: (40.64, 29.73),
    2: (20.09, 38.99),
    3: (1.28, 63.08),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (3.078, 4.74671e-05, -1.53486e-07, 2.05563e-10),
    4: (-0.434, 3.99175e-05, -1.74455e-07, -4.22291e-10),
    15: (-0.33, 6.04462e-05, 1.92918e-07, 4.15648e-10),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (87.517, 1.8, 1.58913),  # 1
        (15.319, 4.23, None),
        (44.338, 2.4, 1.52542),
        (17.169, 5.72, None),
        (22.828, 3.61, 1.6727),  # 5
        (48.349, d6, None),
        (0.0, 0.8, None),
        (23.224, 4.19, 1.65844),
        (0.0, 5.67, None),
        (-36.893, 2.03, 1.76182),  # 10
        (74.746, 0.3, None),
        (21.207, 4.0, 1.48749),
        (-46.231, 4.62, None),
        (-84.886, 2.5, 1.52542),
        (-64.507, d15, None),  # 15
        (0.0, 0.62, 1.51633),
        (0.0, 1.21, None),
        (0.0, 0.45, 1.542),
        (0.0, 2.8, 1.54424),
        (0.0, 0.15, None),  # 20
        (0.0, 0.76, 1.5231),
        (0.0, 1.06, None),  # 22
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
