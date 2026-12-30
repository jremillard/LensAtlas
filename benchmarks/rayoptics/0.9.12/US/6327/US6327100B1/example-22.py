"""Zoom lens, 8 elements, 38.9 to 131.001 mm, f/4.84 to 12.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d16
    1: (2.0, 0.6, 9.04323, 7.257113),
    2: (6.01171, 1.02474, 4.57222, 23.15877),
    3: (9.49632, 1.39939, 0.95, 56.071113),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9054e-06, -7.8075e-08, 4.0479e-09, -2.5101e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 7.6068e-05, 1.4543e-07, -1.3692e-07, 4.8791e-09),
    11: (0.0, 0.00018989, -1.7894e-06, 8.8543e-08, -9.3587e-10),
    15: (0.0, 1.5988e-06, 8.3859e-07, -9.6874e-09, 1.1964e-10),
}  # fmt: skip


def rows(d4, d7, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (11.2486, 2.5, 1.51633),  # 1
        (-47.0932, 0.1, None),
        (-49.756, 1.0, 1.8061),
        (49.0566, d4, None),
        (-21.6874, 1.1168, 1.788),  # 5
        (-38.6082, 0.8149, None),
        (0.0, d7, None),
        (21.642, 3.1231, 1.7725),
        (10.3018, 3.4298, 1.51633),
        (-16.0625, d10, None),  # 10
        (-8.3804, 0.85, 1.788),
        (-21.7095, 0.11, None),
        (-23.7221, 3.25, 1.84666),
        (-13.9829, 0.9255, None),
        (-11.4447, 1.0, 1.741),  # 15
        (-32.3585, d16, None),  # 16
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
