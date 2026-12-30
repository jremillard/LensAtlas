"""Zoom lens, 13 elements, 9.167 to 69.068 mm, f/2.86 to 4.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d28
    1: (2.0, 24.89272, 9.14744, 2.40978, 1.501207),
    2: (19.52429, 9.92521, 2.70979, 15.81241, 1.503041),
    3: (32.34403, 2.05, 1.24286, 24.76205, 1.502345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.936e-05, 1.3409e-06, -3.2351e-08, 3.1365e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (98.4799, 1.3, 1.84666),  # 1
        (48.6631, 3.9748, 1.72916),
        (-456.9251, 0.1, None),
        (33.6174, 2.9436, 1.497),
        (71.473, d5, None),  # 5
        (110.5582, 1.2, 1.804),
        (9.4449, 3.7507, None),
        (-47.0877, 0.9, 1.757),
        (13.7022, 2.189, 1.84666),
        (40.7557, 0.3079, None),  # 10
        (16.9759, 1.6683, 1.84666),
        (31.373, d12, None),
        (0.0, 0.5, None),
        (21.0685, 2.9044, 1.497),
        (-27.0582, 1.6547, None),  # 15
        (12.8487, 4.8132, 1.7725),
        (71.7818, 0.5823, None),
        (-36.6534, 0.9, 1.72151),
        (10.8184, d19, None),
        (20.0846, 0.9, 1.83481),  # 20
        (10.585, 5.0778, 1.5725),
        (-36.494, d22, None),
        (20.7863, 2.9816, 1.58313),
        (114.8135, 3.47623, None),
        (0.0, 2.76, 1.51633),  # 25
        (0.0, 2.0, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
