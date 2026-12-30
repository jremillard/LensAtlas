"""Zoom lens for extended depth of focus, base lens, 1.7 to 3.4 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.088  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.216, 0.051),
    2: (1.724, 1.543),
    3: (0.252, 3.015),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.0, 0.006371, -0.002286, 0.0008304, -7.019e-05),
    4: (0.0, 0.0, 0.004805, -0.0003665, 0.0005697, -6.715e-05),
    5: (0.0, 0.0, 0.01626, 0.001943, -0.001137, 0.000122),
    8: (0.0, 0.0, 0.00398, 0.0242, -0.009816, 0.002263),
    9: (0.0, -0.001508, -0.1091, -0.3253, 1.115, -1.484),
    10: (0.0, 0.0, 0.9101, -1.604, 5.812, -9.733),
    11: (0.0, -0.9113, 1.664, -5.057, 22.32, -30.98),
    12: (0.0, 0.1087, 0.04032, -2.75, 9.654, -10.45),
    13: (0.0, 0.0, -0.4609, -0.3817, 6.283, -7.484),
    14: (0.0, 0.0, -0.8859, 4.156, -3.681, 0.675),
    15: (0.0, 0.5526, -0.1522, -0.5744, 1.249, -1.266),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.5383, 0.52953, 1.481),  # 1
        (0.0, 0.24435, 1.525),
        (0.0, 0.10669, 1.481),
        (-9.858, d4, None),
        (-4.2642, 0.02, 1.481),  # 5
        (0.0, 0.4, 1.525),
        (0.0, 0.02, 1.481),
        (4.29918, d8, None),
        (0.82831, 0.78696, 1.37),
        (-22.058, 0.4, 1.62),  # 10
        (0.687, 0.23208, 1.37),
        (3.14491, 0.57974, 1.62),
        (-1.1075, 0.29105, 1.37),
        (-1.3847, 0.14803, 1.62),
        (2.09489, 0.96631, 1.37),  # 15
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["image"] = focus(lens)
print(json.dumps(out))
