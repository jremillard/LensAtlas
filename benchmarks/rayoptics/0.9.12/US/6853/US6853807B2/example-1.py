"""Zoom lens, 9 elements, 5.1 to 14.7 mm, f/2.24 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d12, d14, d18
    1: (12.037, 2.038, 2.546, 1.01145),
    2: (4.771, 7.101, 1.749, 1.015176),
    3: (1.0, 13.534, 0.5, 1.019624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00017088362, -5.9468528e-07, 1.7670065e-07, -2.1232398e-10),
    6: (0.0, -0.00078520204, -1.8852025e-05, -2.2264586e-07, 6.2844746e-09),
    12: (0.0, 0.0012126439, 6.8930495e-05, -2.9394404e-06, 4.6789735e-07),
    13: (0.0, -0.0016889906, 4.1032113e-05, -6.7973071e-06, 2.2276351e-07),
}  # fmt: skip


def rows(d8, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.487, 1.0, 1.733922),  # 1
        (10.704, 3.877, None),
        (0.0, 12.4, 1.84666),
        (0.0, 1.5, None),
        (213.855, 1.0, 1.61203),  # 5
        (5.36, 1.317, None),
        (9.257, 1.649, 1.84666),
        (23.872, d8, None),
        (0.0, 0.6, None),
        (6.464, 6.219, 1.7545),  # 10
        (-7.306, 1.0, 1.84666),
        (33.98, d12, None),
        (-17.735, 3.475, 1.5251),
        (-5.8, d14, None),
        (-10.504, 1.0, 1.48749),  # 15
        (-32.714, 0.109, None),
        (0.0, 2.0, 1.5168),
        (0.0, d18, None),  # 18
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
