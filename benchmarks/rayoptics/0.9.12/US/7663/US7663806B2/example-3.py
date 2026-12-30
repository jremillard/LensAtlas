"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d31
    1: (1.605, 2.895, 1.344, 0.003210216),
    2: (1.56, 2.814, 1.469, 0.003371564),
    3: (1.539, 2.777, 1.527, 0.003364456),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.006212, 0.003883, -0.0007525, 3.966e-06, 1.208e-05, -7.96e-07, -6.206e-08, 4.472e-09, 5.446e-10, -4.192e-11),
    2: (-3.798, 0.006261, 0.002704, -0.0005091, 8.604e-06, 1.364e-06, -2.474e-07, 5.023e-08, 9.743e-10, -6.726e-10, 3.039e-11),
    20: (0.0, 0.0, -0.0005251, 0.007775, -0.001521, -0.003188, 0.003687, -0.001843, 0.0003962, 0.0, 0.0),
    21: (0.0, 0.0, 0.000836, 0.01104, -0.007711, 0.0009036, 0.002775, -0.002112, 0.0004905, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-11.047, 1.083, 1.491),  # 1
        (641.847, 1.423, None),
        (8.887, 0.464, 1.713),
        (4.891, d4, None),
        (7.166, 0.464, 1.773),  # 5
        (3.125, 1.361, None),
        (-63.758, 0.387, 1.805),
        (3.869, d8, None),
        (16.355, 0.928, 1.773),
        (3.086, 1.418, 1.699),  # 10
        (-42.559, d11, None),
        (0.0, 0.0, None),
        (5.076, 1.841, 1.847),
        (-18.252, 0.117, None),
        (-10.46, 0.232, 1.834),  # 15
        (2.302, 0.968, 1.532),
        (-30.605, 0.046, None),
        (5.327, 0.963, 1.487),
        (-5.017, 0.131, None),
        (-5.52, 0.464, 1.51),  # 20
        (-7.287, 0.046, None),
        (58.095, 0.186, 1.773),
        (3.734, 1.226, 1.497),
        (-6.688, 0.046, None),
        (-16.561, 0.186, 1.805),  # 25
        (3.996, 1.352, 1.497),
        (-5.937, 0.046, None),
        (6.761, 1.295, 1.497),
        (-6.035, 1.417, None),
        (0.0, 3.866, 1.517),  # 30
        (0.0, d31, None),  # 31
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
