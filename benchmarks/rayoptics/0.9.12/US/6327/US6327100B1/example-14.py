"""Zoom lens, 9 elements, 38.901 to 170.51 mm, f/4.82 to 13.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d12, d18
    1: (2.0, 4.05726, 6.6182, 7.189508),
    2: (8.28701, 2.79254, 3.85187, 23.543402),
    3: (16.24547, 3.45195, 0.70625, 54.665205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.1413e-06, -3.231e-08, 2.1936e-09, -1.6581e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -6.2449e-05, -1.4278e-06, 9.6247e-08, -3.4425e-09),
    12: (0.0, 6.0235e-05, -2.3375e-07, -6.03e-08, 8.9424e-10),
    13: (0.0, 0.00038259, 2.8864e-06, -9.9366e-08, 2.0212e-09),
    16: (0.0, 2.6439e-05, 9.2963e-08, -1.5396e-08, 8.7003e-11),
}  # fmt: skip


def rows(d4, d9, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (14.3382, 2.5556, 1.497),  # 1
        (-32.881, 0.1, None),
        (-32.881, 1.0, 1.788),
        (146.7425, d4, None),
        (-34.4464, 0.8259, 1.788),  # 5
        (31.0427, 1.2343, None),
        (0.0, 0.6, None),
        (28.7619, 0.9265, 1.75251),
        (-33.6187, d9, None),
        (29.7595, 0.7123, 1.80518),  # 10
        (10.199, 4.0, 1.48749),
        (-10.3343, d12, None),
        (-8.3096, 0.7, 1.788),
        (61.6854, 0.1, None),
        (73.2586, 3.7, 1.84666),  # 15
        (-18.5768, 3.8, None),
        (-10.0069, 0.77, 1.788),
        (-23.5186, d18, None),  # 18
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
