"""Zoom lens, 6 elements, 39.6 to 120.08 mm, f/3.9 to 11.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.74, 8.19),
    2: (8.62, 33.46102),
    3: (3.23, 84.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.8016e-05, -2.5221e-07, 4.3574e-09, -3.9193e-11),
    4: (0.0, -1.8686e-05, 4.2045e-08, 6.2129e-09, -9.434e-11),
    8: (-3.3423, -1.7355e-05, 3.2906e-07, -8.9883e-09, 8.9295e-11),
    9: (69.958, 0.00013193, 1.1462e-06, -1.2949e-08, 1.2449e-10),
    10: (-399.41, -1.0776e-05, 2.3752e-06, -2.8387e-08, 1.8777e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (478.411, 2.5, 1.525),  # 1
        (-80.267, 0.9, None),
        (-25.519, 1.6, 1.583),
        (196.566, 4.5, None),
        (32.633, 3.5, 1.50137),  # 5
        (-32.288, 0.5, None),
        (-86.372, 2.5, 1.525),
        (-22.085, d8, None),
        (-82.716, 2.2, 1.525),
        (-84.163, 6.51, None),  # 10
        (-10.995, 1.5, 1.6968),
        (-26.869, d12, None),  # 12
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
