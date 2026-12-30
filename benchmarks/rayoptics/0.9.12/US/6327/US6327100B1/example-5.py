"""Zoom lens, 9 elements, 38.9 to 150.7 mm, f/4.14 to 12.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d11, d16
    1: (2.0, 6.39422, 7.062933),
    2: (7.713, 3.00182, 24.106096),
    3: (10.40671, 0.95, 58.736409),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.0535e-05, 1.9296e-08, 3.0475e-09, -5.8121e-12),
    4: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    7: (0.0, -7.128e-05, -4.1495e-07, 2.306e-08, -6.7226e-10),
    11: (0.0, 6.2665e-05, -4.1609e-06, 9.2323e-08, -1.1671e-09),
    12: (0.0, 0.00032589, -1.5702e-06, 7.9979e-09, 5.9805e-10),
    14: (0.0, 3.9093e-05, -6.6786e-07, 5.7562e-10, 8.294e-12),
}  # fmt: skip


def rows(d3, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.9969, 2.977, 1.48749),  # 1
        (-33.2193, 0.95, 1.79952),
        (98.1161, d3, None),
        (-24.0737, 0.9, 1.788),
        (113.4698, 1.0752, None),  # 5
        (0.0, 0.7778, None),
        (39.8077, 1.65, 1.7552),
        (-21.6857, 3.1669, None),
        (40.742, 1.05, 1.84666),
        (10.7486, 4.8299, 1.48749),  # 10
        (-12.2382, d11, None),
        (-8.8842, 1.1, 1.788),
        (-1955.7589, 5.52, 1.84666),
        (-15.6572, 1.2399, None),
        (-12.7714, 1.35, 1.788),  # 15
        (-103.1745, d16, None),  # 16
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
