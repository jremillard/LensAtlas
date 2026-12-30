"""Zoom lens, 10 elements, 8.048 to 38.757 mm, f/2.88 to 4.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.4  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.8, 18.15, 8.62, 3.58),
    2: (10.1, 6.59, 9.6, 6.73),
    3: (18.34, 1.71, 19.76, 4.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (1.826, -0.000143848, 3.29825e-07, 1.52442e-07, 0.0),
    12: (0.0, 3.01488e-05, 8.1503e-07, 2.16546e-07, 0.0),
    18: (0.0, 3.59845e-05, -1.74722e-05, 7.23073e-07, -1.56839e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (26.272, 1.0, 1.84666),  # 1
        (18.575, 3.4, 1.741),
        (130.489, d3, None),
        (57.666, 0.9, 1.883),
        (8.282, 2.4, None),  # 5
        (0.0, 0.85, 1.883),
        (15.434, 0.99, None),
        (13.647, 2.3, 1.92286),
        (60.518, d9, None),
        (0.0, 1.0, None),  # 10
        (14.164, 2.0, 1.7433),
        (-33.166, 0.2, None),
        (5.685, 2.2, 1.58913),
        (16.732, 0.01, 1.56384),
        (16.732, 0.8, 1.84666),  # 15
        (4.631, d16, None),
        (15.194, 2.0, 1.7433),
        (149.038, d18, None),
        (0.0, 0.95, 1.54771),
        (0.0, 0.6, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 22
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
