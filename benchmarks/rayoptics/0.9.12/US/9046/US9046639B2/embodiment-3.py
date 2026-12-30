"""Miniature camera lens, 5 elements, 2.003 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-5.78726, 0.155463, -0.00173329, 0.0927205, -0.098807, -0.0216276, 0.20749, -0.128509),
    2: (0.0, 0.154048, 0.124746, 0.30923, -0.169113, 0.0892526, 0.625875, 1.35023),
    3: (0.0, -0.0121549, 0.276236, -0.356946, 0.145128, 3.41062, -1.28476, -4.81488),
    4: (0.0, -0.133303, -0.162327, 0.76253, 0.139438, -0.565425, -4.44073, -0.64584),
    6: (0.0, -1.13877, 1.25317, -5.60963, 6.22852, 0.361692, 3.13013, -1.58289),
    7: (-42.1804, -0.369536, 0.253696, -0.0938471, -0.0191917, 0.334054, 0.338996, -0.704954),
    8: (0.0, -0.116794, 0.073989, 0.217623, -0.105776, -0.11115, 0.0974665, -0.0160674),
    9: (-3.55858, -0.404259, 0.374833, -0.161306, 0.00878373, 0.133317, 0.065322, -0.0707647),
    10: (-7.1584, -0.206369, 0.10042, -0.00471107, -0.0223964, 0.0026127, 0.00517314, -0.00126513),
    11: (-4.15364, -0.179927, 0.0956212, -0.0478103, 0.00976658, 0.000213109, -0.000809542, 0.000237813),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.54694, 0.23, 1.544),  # 1
    (1.40693, 0.519, None),
    (1.06534, 0.433, 1.544),
    (9.21641, 0.035, None),
    (0.0, 0.333, None),  # 5
    (-3.55382, 0.251, 1.614),
    (2.07094, 0.05, None),
    (4.18838, 0.957, 1.544),
    (-0.54457, 0.05, None),
    (1.42506, 0.303, 1.544),  # 10
    (0.46881, 0.443, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.1, None),
    (0.0, 0.4, 1.517),
    (0.0, 0.1, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
# From surface 11, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
