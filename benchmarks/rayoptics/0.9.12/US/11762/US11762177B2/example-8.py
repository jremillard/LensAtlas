"""Zoom lens, 19 elements, 4.5 to 175.98 mm, f/1.65 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.23  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 47.8, 9.14, 1.99, 3.5, 5.418169),
    2: (38.37, 10.08, 2.4, 8.43, 3.8, 5.411904),
    3: (46.65, 1.8, 1.4, 1.99, 11.24, 5.37566),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.58093, 1.16634e-05, 2.6479e-07, -5.72607e-09, 3.75124e-12),
    21: (0.0, 6.45917e-05, 5.17998e-07, -2.1403e-08, 1.62997e-10),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (94.601, 1.48, 1.804),  # 1
        (43.246, 5.96, 1.497),
        (-1333.376, 0.15, None),
        (96.543, 1.32, 1.6968),
        (35.103, 5.67, 1.497),  # 5
        (709.98, 0.15, None),
        (35.264, 5.37, 1.497),
        (897.777, d8, None),
        (100.464, 0.72, 1.83481),
        (8.377, 3.56, None),  # 10
        (-97.297, 0.52, 1.7725),
        (18.917, 2.61, None),
        (-16.315, 0.51, 1.6968),
        (-952.924, 0.1, None),
        (33.316, 2.9, 1.85478),  # 15
        (-25.188, d16, None),
        (0.0, d17, None),
        (14.745, 5.29, 1.497),
        (82.484, 3.33, None),
        (13.718, 4.18, 1.58313),  # 20
        (70.8, 0.54, None),
        (874.018, 0.6, 1.74951),
        (9.942, 5.03, 1.497),
        (-59.73, 0.15, None),
        (19.698, 3.47, 1.497),  # 25
        (-11.743, 0.5, 1.713),
        (-48.168, d27, None),
        (2095.961, 1.51, 1.95906),
        (-13.675, 0.5, 1.91082),
        (8.539, d30, None),  # 30
        (10.849, 4.3, 1.60311),
        (-8.875, 0.5, 1.84666),
        (-15.742, d33, None),  # 33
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
