"""Zoom lens, 16 elements, 28.92 to 102.02 mm, f/4.5 to 7.625. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d26, d31
    1: (1.25, 12.853, 9.53454),
    2: (15.54, 5.873, 29.4044),
    3: (20.97, 1.207, 68.84635),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 4.6567e-05, 1.6608e-07, -4.0245e-10, 7.614e-12),
}  # fmt: skip


def rows(d10, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-82.5283, 1.25, 1.741),  # 1
        (8479.1527, 1.0288, None),
        (109.7348, 2.2603, 1.53172),
        (-234.4198, 0.75, None),
        (-104.1899, 0.85, 1.834),  # 5
        (35.3417, 0.3, None),
        (39.3253, 4.5192, 1.65844),
        (-20126.4985, 0.12, None),
        (38.2462, 5.5542, 1.6583),
        (-81.993, d10, None),  # 10
        (161.3593, 0.5, 1.7859),
        (12.1902, 0.7721, None),
        (20.1078, 3.1941, 1.7847),
        (-324.9518, 2.9127, None),
        (-12.294, 0.6569, 1.6583),  # 15
        (-14.248, 2.5569, None),
        (0.0, 3.4906, None),
        (-39.4065, 1.9818, 1.5927),
        (-23.5086, 1.0128, None),
        (-77.1442, 2.2237, 1.50137),  # 20
        (-27.378, 0.12, None),
        (71.2472, 0.85, 1.84666),
        (17.8516, 4.0993, 1.60881),
        (-19.8521, 0.85, None),
        (-20.0533, 1.5717, 1.7725),  # 25
        (-21.5906, d26, None),
        (-49.9729, 3.4179, 1.78472),
        (-20.4693, 2.653, None),
        (-13.9632, 0.1, 1.52492),
        (-14.05, 0.9444, 1.7859),  # 30
        (57.0622, d31, None),  # 31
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
