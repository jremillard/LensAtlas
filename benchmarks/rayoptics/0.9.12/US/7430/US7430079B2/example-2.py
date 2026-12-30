"""Zoom lens, 8 elements, 6.73 to 64.39 mm, f/2.8 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.34  # no value depends on it

POSITIONS = {  # d3, d8, d13, d15
    1: (1.0, 23.12, 3.1, 10.05),
    2: (9.75, 9.07, 5.35, 12.59),
    3: (13.81, 1.4, 27.59, 4.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.53316e-06, -1.21007e-08, 3.56951e-11, 0.0),
    4: (0.0, 0.000432539, -3.97769e-06, 2.06282e-08, 0.0),
    5: (0.0, 5.18041e-05, 1.25895e-05, -5.39018e-08, 0.0),
    6: (0.0, -5.28943e-05, 7.5578e-06, -2.89516e-08, 0.0),
    10: (-0.943, 0.000340587, -3.06992e-06, 2.74113e-07, -1.68783e-08),
    11: (2.757, 0.000104729, -9.4826e-06, 1.90465e-07, -1.22181e-08),
    14: (-1.077, -0.000257269, -6.53299e-06, -1.62104e-07, -2.1417e-09),
    15: (0.0, -0.000259178, -5.19174e-06, -3.14738e-07, 4.88098e-09),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.809, 1.0, 2.0017),  # 1
        (16.163, 4.1, 1.76802),
        (-117.361, d3, None),
        (-15.37, 1.0, 1.8061),
        (8.729, 2.6, None),  # 5
        (24.332, 0.8, 1.8061),
        (9.689, 2.4, 2.0017),
        (35.185, d8, None),
        (0.0, -1.0, None),
        (5.112, 3.1, 1.497),  # 10
        (-111.184, 0.1, None),
        (6.163, 0.45, 1.84666),
        (4.167, d13, None),
        (29.093, 2.2, 1.497),
        (-23.912, d15, None),  # 15
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 19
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
