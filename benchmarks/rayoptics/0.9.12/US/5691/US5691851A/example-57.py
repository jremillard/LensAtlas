"""Zoom lens, 11 elements, 29.02 to 102.93 mm, f/4.3 to 9.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d11, d15, d20
    1: (3.23, 10.22, 3.94, 1.89, 7.47, 5.545615),
    2: (2.74, 6.98, 6.28, 3.65, 1.6, 27.34816),
    3: (2.06, 1.48, 7.61, 4.98, 0.94, 53.94791),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0424469, 1.352843e-06, 5.73837e-09, 8.67295e-12),
    4: (-0.547589, 7.02788e-06, -1.35496e-08, 4.21134e-10),
    10: (2.23721, -5.06631e-05, -3.083e-07, 4.80718e-10),
    13: (-3.70488, -6.7489e-05, 2.51964e-07, 6.44437e-10),
}  # fmt: skip


def rows(d2, d4, d8, d11, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (116.6, 2.9, 1.846659),  # 1
        (-133.737, d2, None),
        (-38.396, 1.2, 1.743198),
        (31.715, d4, None),
        (16.188, 1.8, 1.834),  # 5
        (17.832, 3.65, 1.58913),
        (-17.609, 1.0, 1.755199),
        (-35.961, d8, None),
        (0.0, 2.0, None),
        (-17.346, 1.2, 1.805181),  # 10
        (-99.21, d11, None),
        (100.108, 3.7, 1.73077),
        (-18.145, 0.3, None),
        (-26.073, 2.3, 1.51633),
        (-17.716, d15, None),  # 15
        (-83.277, 1.2, 1.804),
        (21.161, 4.3, 1.698947),
        (283.203, 4.22, None),
        (-21.138, 1.5, 1.772499),
        (-110.226, d20, None),  # 20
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
