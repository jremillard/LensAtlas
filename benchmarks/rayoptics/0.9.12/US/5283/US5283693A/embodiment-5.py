"""Zoom lens, 4 elements, 36 to 68 mm, f/4.6 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (17.516, 47.031075),
    2: (9.117, 58.696817),
    3: (3.401, 73.693008),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.0746, -1.2025e-05, 5.2533e-08, -3.2581e-11),
    2: (0.0, -1.4468e-05, 8.7723e-08, 7.8426e-10),
    3: (-0.6684, -1.196e-05, 1.4748e-07, 6.0246e-10),
    4: (-0.04415, -5.1352e-05, 1.3347e-07, -1.3437e-09),
    5: (0.2368, -2.2771e-05, 3.6746e-08, -1.2825e-09),
    6: (-2.3009, 3.0913e-05, 4.5464e-08, -6.8843e-10),
    7: (1.6965, 0.00015665, -5.4318e-07, -1.7532e-08),
    8: (-1.2197, 0.00019799, 3.2779e-07, -5.7687e-09),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (75.735, 1.053, 1.7856),  # 1
        (12.961, 4.981, None),
        (34.298, 3.212, 1.5834),
        (-789.341, d4, None),
        (11.984, 5.74, 1.51728),  # 5
        (-62.338, 4.287, None),
        (-20.125, 3.539, 1.7557),
        (-65.187, d8, None),  # 8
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
