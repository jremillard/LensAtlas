"""Zoom lens, 13 elements, 4.5 to 99.02 mm, f/1.67 to 3.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.22  # no value depends on it

POSITIONS = {  # d7, d14, d19, d25
    1: (0.85, 24.56, 7.8, 9.36),
    2: (24.11, 1.3, 13.93, 3.23),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.202058, -0.0028815869, 0.00039943435, 3.2140571e-05, -2.6235335e-07, -1.2487338e-06, -3.7202281e-07, -2.4727401e-08, 2.3853316e-08),
    14: (0.1749354, -0.0030483447, 0.00022579074, 1.6640159e-05, -2.3618607e-06, -1.1193137e-06, -2.9528632e-07, -3.8343963e-08, 2.2866928e-08),
    17: (0.0256088, 0.00011243008, 5.772893e-05, 1.3271375e-05, 4.6852087e-07, -3.8121064e-07, -5.8228923e-08, 2.8185823e-08, -2.3735806e-09),
}  # fmt: skip


def rows(d7, d14, d19, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (59.9932, 1.4, 1.84666),  # 1
        (29.8701, 5.41, 1.497),
        (118.6221, 0.1, None),
        (47.2715, 3.75, 1.62299),
        (343.5255, 0.1, None),  # 5
        (26.1218, 3.3, 1.72916),
        (79.1617, d7, None),
        (78.9942, 0.7, 1.90366),
        (5.8156, 3.3, None),
        (-24.6951, 0.71, 1.883),  # 10
        (10.7517, 2.8, 1.92286),
        (-38.5186, 0.1, None),
        (25.0, 0.9, 1.50957),
        (20.0, d14, None),
        (0.0, 1.4, None),  # 15
        (9.7443, 3.2, 1.80348),
        (35.752, 0.65, None),
        (10.2, 0.64, 1.94595),
        (7.15, d19, None),
        (22.126, 3.0, 1.48749),  # 20
        (-11.6853, 0.35, None),
        (-9.2827, 0.68, 1.84666),
        (-24.049, 0.1, None),
        (116.4334, 1.95, 1.713),
        (-14.6797, d25, None),  # 25
        (0.0, 1.61, 1.5168),
        (0.0, 1.36, None),
        (0.0, 0.32, 1.5168),
        (0.0, 0.88, None),  # 29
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
