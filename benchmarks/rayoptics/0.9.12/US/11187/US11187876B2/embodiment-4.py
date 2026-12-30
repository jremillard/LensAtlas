"""Zoom lens, 29 elements, 20 to 160 mm, f/2.8 to 3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 486.1  # nm
STOP = 31
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d27, d30
    1: (0.39, 41.79, 9.4),
    2: (33.49, 5.4, 12.69),
    3: (44.85, 5.82, 0.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    8: (0.633538, 2.13961e-07, 2.49684e-11, -1.21667e-13, 2.02965e-16, -1.87004e-19, 8.67842e-23, -1.59245e-26),
    19: (1.60063, -3.65682e-07, -5.37872e-09, -6.29839e-12, 2.76307e-13, -2.46779e-15, 8.97129e-18, -1.2133e-20),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (303.002, 3.2, 1.7725),  # 1
        (55.228, 24.25, None),
        (-109.283, 2.7, 1.7725),
        (-949.635, 0.2, None),
        (120.281, 5.64, 1.92286),  # 5
        (250.546, 2.0, None),
        (217.047, 12.08, 1.62041),
        (-138.331, 5.92, None),
        (1402.427, 9.79, 1.497),
        (-98.925, 2.5, 1.8),  # 10
        (-265.35, 0.2, None),
        (149.654, 2.5, 1.738),
        (55.521, 16.88, 1.497),
        (-472.637, 2.14, None),
        (129.099, 10.7, 1.53775),  # 15
        (-169.638, 0.2, None),
        (81.356, 6.42, 1.76385),
        (200.443, d18, None),
        (52.241, 1.2, 1.883),
        (18.862, 4.87, None),  # 20
        (170.42, 4.31, 1.84666),
        (-33.527, 0.7, 1.7725),
        (72.187, 4.0, None),
        (-24.222, 0.7, 1.72916),
        (432.864, 0.16, None),  # 25
        (67.073, 4.0, 1.65412),
        (-59.181, d27, None),
        (-35.29, 0.9, 1.6516),
        (116.27, 2.49, 1.8081),
        (-575.295, d30, None),  # 30
        (0.0, 1.3, None),
        (971.289, 4.44, 1.755),
        (-59.576, 0.2, None),
        (67.388, 4.89, 1.618),
        (-223.816, 0.2, None),  # 35
        (82.121, 5.18, 1.497),
        (-100.168, 1.2, 2.001),
        (1380.466, 0.2, None),
        (51.87, 7.6, 1.51633),
        (-57.577, 1.1, 1.7725),  # 40
        (122.553, 26.76, None),
        (52.095, 4.8, 1.48749),
        (-52.515, 1.79, None),
        (28.53, 5.69, 1.48749),
        (-43.203, 1.0, 2.00069),  # 45
        (26.845, 2.89, None),
        (-762.404, 6.91, 1.8081),
        (-16.178, 1.0, 1.883),
        (-301.63, 7.95, None),
        (35.204, 4.76, 1.48749),  # 50
        (-32620.679, 37.93, None),  # 51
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
