"""Zoom lens, 12 elements, 4.49 to 167.49 mm, f/3.25 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d25
    1: (0.29, 26.82, 2.62, 2.61, 6.55),
    2: (11.39, 10.39, 3.07, 3.43, 15.41),
    3: (33.62, 0.56, 6.74, 21.11, 2.56),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.716273, -0.000153471, 1.74966e-05, 4.69757e-07),
    13: (-15241.7, -0.000233725, 3.56175e-05, 0.0),
    17: (-12.4423, 0.000867991, 3.17416e-05, 0.0),
    18: (-77.6547, -0.000202924, 4.85483e-05, 0.0),
    20: (-0.523051, -7.19566e-05, 6.91265e-06, 0.0),
    22: (4.33555, -0.000112432, -2.24135e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (50.074, 0.9, 1.91082),  # 1
        (26.329, 4.0, 1.497),
        (-66737.393, 0.05, None),
        (26.869, 3.25, 1.59282),
        (182.166, d5, None),  # 5
        (104.351, 0.4, 1.83481),
        (6.031, 3.62, None),
        (-17.501, 0.35, 1.83481),
        (30.358, 0.05, None),
        (14.338, 1.6, 1.95906),  # 10
        (149.764, d11, None),
        (7.165, 1.94, 1.4971),
        (230.856, 1.65, None),
        (0.0, 0.65, None),
        (7.772, 0.4, 2.00069),  # 15
        (5.903, 0.6, None),
        (11.002, 1.83, 1.4971),
        (-33.857, 0.0, None),
        (0.0, d19, None),
        (-14.637, 0.5, 1.55624),  # 20
        (20.021, d21, None),
        (16.622, 4.2, 1.502),
        (-9.758, 0.2, None),
        (-8.871, 0.5, 1.61),
        (-13.189, d25, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),  # 27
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[24:-1])
print(json.dumps(out))
