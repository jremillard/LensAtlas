"""Zoom lens, 11 elements, 16.146 to 53.843 mm, f/3.65 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.81  # no value depends on it

POSITIONS = {  # d3, d9, d11, d17, d21, d25
    1: (0.47981, 3.46925, 18.75306, 6.1318, 27.35054, 0.50001),
    2: (8.94913, 3.31521, 8.22939, 2.96958, 39.92413, 0.500003),
    3: (23.54063, 4.34035, 2.59987, 1.64988, 52.30469, 0.499987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.52979e-05, -1.46723e-06, 1.40955e-08, -5.75258e-11),
    7: (0.0, 3.02092e-05, -1.53901e-06, 1.44769e-08, -6.26901e-11),
    13: (0.0, -8.40542e-06, -4.37152e-07, 1.0374e-08, -2.45238e-10),
    14: (0.0, 2.47361e-05, -6.21729e-07, 1.3769e-08, -2.72842e-10),
    18: (-0.92674, -1.83059e-05, -3.30349e-08, -2.28321e-09, -6.15846e-13),
    19: (0.0, 3.19375e-05, 3.31577e-08, -2.88956e-09, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d17, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (46.03179, 1.30005, 1.84666),  # 1
        (31.2294, 5.51888, 1.7725),
        (152.04501, d3, None),
        (51.0712, 0.97002, 2.001),
        (10.77721, 6.63709, None),  # 5
        (-42.16678, 0.79999, 1.7703),
        (38.75553, 0.96368, None),
        (30.38725, 4.33203, 1.84666),
        (-29.02408, d9, None),
        (-21.91807, 0.8, 1.6485),  # 10
        (-79.56447, d11, None),
        (0.0, 1.44994, None),
        (18.62497, 4.02774, 1.51633),
        (-25.81393, 0.09995, None),
        (20.81187, 4.01271, 1.51742),  # 15
        (-19.74213, 1.44999, 1.834),
        (19.22015, d17, None),
        (20.95766, 5.30002, 1.58913),
        (-22.01066, 0.10001, None),
        (42.3606, 0.79999, 1.90366),  # 20
        (16.4455, d21, None),
        (0.0, 0.7, 1.5377),
        (0.0, 1.5, None),
        (0.0, 0.7, 1.5),
        (0.0, d25, None),  # 25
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
