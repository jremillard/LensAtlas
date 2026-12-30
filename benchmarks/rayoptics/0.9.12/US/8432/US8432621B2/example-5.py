"""Zoom lens, 15 elements, 14.228 to 147.079 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 3.321, 12.192, 6.1447, 4.828, 12.822),
    2: (21.296, 3.136, 6.797, 1.0687, 2.143, 33.929),
    3: (43.887, 6.038, 1.147, 0.8007, 1.509, 45.801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3309.998, 1.55574e-05, -1.02019e-07, 4.01846e-10, 0.0),
    8: (-0.77, 4.30227e-05, 4.7396e-08, -1.33928e-10, 0.0),
    13: (0.0, 5.08661e-06, 0.0, 0.0, 0.0),
    17: (-1.781, 2.41364e-06, -1.1699e-06, 2.06488e-08, -3.47989e-10),
    18: (658.555, -1.02181e-06, -1.08461e-06, 1.67956e-08, -3.03913e-10),
    22: (2.803, 7.30987e-10, 2.25867e-07, 2.15579e-11, -1.13078e-12),
    23: (-0.8, 0.00010711, 4.45392e-07, 3.3402e-09, 2.53116e-11),
    27: (0.0, -3.54324e-06, 3.40959e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (73.3366, 2.1, 1.8),  # 1
        (41.8069, 0.3, None),
        (41.5406, 6.3243, 1.497),
        (383.8002, 0.15, None),
        (49.1466, 5.808, 1.618),  # 5
        (254.251, d6, None),
        (-700.7803, 1.2, 1.8061),
        (12.8607, 5.49, None),
        (-42.5744, 0.9, 1.8061),
        (53.5012, 0.15, None),  # 10
        (24.7181, 3.4835, 1.80518),
        (-34.4999, d12, None),
        (-16.9, 0.811, 1.63387),
        (-11.7885, 0.4985, 1.6968),
        (-1152.3238, d15, None),  # 15
        (0.0, d16, None),
        (23.6438, 2.5344, 1.58913),
        (-348.4591, 0.15, None),
        (29.883, 3.7125, 1.618),
        (-21.6873, 0.9, 1.90366),  # 20
        (392.8662, d21, None),
        (23.657, 9.3089, 1.497),
        (-25.9667, 5.38, None),
        (-35.9883, 3.9867, 1.53172),
        (-15.971, 1.2, 1.883),  # 25
        (-191.6172, 2.6864, 1.69895),
        (-77.0742, d27, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.745, None),  # 29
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
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
