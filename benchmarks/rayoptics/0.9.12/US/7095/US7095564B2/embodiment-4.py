"""Zoom lens, 10 elements, 4.425 to 20.35 mm, f/2.89 to 4.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d10, d11, d18, d20
    1: (1.0, 8.095, 4.494, 7.045, 0.800023),
    2: (7.24, 3.256, 2.617, 9.488, 1.245994),
    3: (14.505, 1.2, 1.0, 12.498, 0.7998797),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000184029, -4.83681e-06, 1.03688e-07, -1.32922e-09),
    10: (0.0, -0.000553512, -2.57934e-05, 1.05288e-06, -1.31801e-07),
    12: (0.0, -0.000223709, -8.7769e-07, 3.19167e-07, -1.93115e-08),
    18: (0.0, 0.000800477, 2.50817e-06, 5.14171e-07, -1.09665e-07),
}  # fmt: skip


def rows(d5, d10, d11, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (56.183, 0.9, 1.84666),  # 1
        (22.306, 2.46, 1.7725),
        (129.168, 0.1, None),
        (19.54, 1.9, 1.7725),
        (44.088, d5, None),  # 5
        (31.255, 0.84, 1.835),
        (3.826, 2.1, None),
        (143.581, 2.45, 1.76182),
        (-5.555, 0.74, 1.835),
        (-39.38, d10, None),  # 10
        (0.0, d11, None),
        (8.333, 1.8, 1.58913),
        (-152.107, 0.23, None),
        (7.167, 2.74, 1.48749),
        (14.162, 0.85, 1.84666),  # 15
        (4.894, 0.24, None),
        (5.782, 2.02, 1.48749),
        (-13.873, d18, None),
        (0.0, 0.9, 1.5168),
        (0.0, d20, None),  # 20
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
