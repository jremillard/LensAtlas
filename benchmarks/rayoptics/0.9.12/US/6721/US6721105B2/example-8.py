"""Zoom lens for a digital camera, 14 elements, 9.2394 to 69.0998 mm, f/2.88 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27
    1: (1.4, 17.4652, 2.567, 19.0095),
    2: (11.6216, 6.6875, 0.9209, 31.4212),
    3: (23.5678, 2.0, 0.5, 36.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 5.8871e-06, -1.3199e-07, 5.2518e-10, 2.4739e-11),
    22: (-7.853, -0.00013604, -5.1095e-07, 1.7308e-09, 1.0415e-10),
}  # fmt: skip


def rows(d5, d14, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (63.7829, 1.1, 1.84666),  # 1
        (34.0803, 4.75, 1.6935),
        (-512.6777, 0.1, None),
        (32.1059, 2.8, 1.497),
        (100.1162, d5, None),  # 5
        (46.3193, 0.15, 1.55281),
        (38.4937, 0.8, 1.83481),
        (9.1197, 3.55, None),
        (-18.6308, 0.8, 1.755),
        (48.8492, 0.1, None),  # 10
        (17.9683, 3.1, 1.84666),
        (-24.1829, 0.55, None),
        (-13.8003, 0.8, 1.755),
        (69.2346, d14, None),
        (0.0, 0.5, None),  # 15
        (14.1059, 1.85, 1.603),
        (69.0669, 0.1, None),
        (14.7657, 2.25, 1.497),
        (71.8801, 0.5, None),
        (-38.0948, 0.8, 1.76182),  # 20
        (93.0255, d21, None),
        (21.6243, 4.0, 1.58913),
        (-20.878, 0.1, None),
        (97.7551, 1.0, 1.834),
        (15.0158, 0.7, None),  # 25
        (55.4023, 2.0, 1.48749),
        (-20.3229, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
