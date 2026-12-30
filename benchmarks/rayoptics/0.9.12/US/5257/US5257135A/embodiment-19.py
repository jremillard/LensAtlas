"""Zoom lens, 7 elements, 28.8 to 68.5 mm, f/4.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d9, d14
    1: (1.0, 15.154, 7.0, 36.70921),
    2: (9.388, 7.249, 4.0, 44.503023),
    3: (17.164, 1.5, 1.0, 55.716574),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -1.4892e-07, -7.9441e-09, -6.7699e-12, 0.0, 0.0),
    3: (0.0, -2.3461e-06, 6.4955e-09, 2.6292e-12, 0.0, 0.0),
    4: (0.0, -2.3299e-07, 2.6581e-08, -6.097e-12, 0.0, 0.0),
    5: (0.0, 1.7919e-05, -1.3684e-07, 4.6166e-10, 1.3383e-12, 2.2808e-15),
    7: (0.0, -4.0149e-05, 1.3416e-07, 1.1024e-09, -7.7077e-12, 0.0),
    8: (0.0, -5.9924e-05, 1.2559e-07, -1.4616e-09, -2.6664e-12, 0.0),
    10: (0.0, -5.607e-06, 8.5473e-08, -3.0729e-09, 2.5035e-11, 0.0),
    13: (0.0, 4.7665e-05, -5.6217e-08, -1.6761e-09, 0.0, 0.0),
    14: (0.0, 0.00011266, 1.83e-07, 2.1481e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (244.499, 2.0, 1.80741),  # 1
        (56.843, 1.2, None),
        (29.494, 6.0, 1.691),
        (179.688, d4, None),
        (248.05, 1.7, 1.72),  # 5
        (12.103, 5.3, None),
        (25.589, 2.9, 1.70055),
        (57.892, d8, None),
        (0.0, d9, None),
        (16.522, 4.5, 1.6968),  # 10
        (-30.0, 1.3, 1.70055),
        (-320.581, 5.3, None),
        (-54.723, 4.0, 1.84666),
        (-319.955, d14, None),  # 14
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
