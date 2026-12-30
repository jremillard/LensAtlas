"""Zoom lens for a digital camera, 10 elements, 8.35 to 23.6 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.42  # no value depends on it

POSITIONS = {  # d2, d8, d11, d20, d22
    1: (2.0, 12.232, 9.531, 4.999, 0.0019),
    2: (9.631, 4.601, 6.284, 8.246, 0.0027),
    3: (12.724, 1.508, 0.971, 13.558, 0.0051),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (0.0, -0.0005272, -6.482e-06, -1.058e-07),
}  # fmt: skip


def rows(d2, d8, d11, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.193, 5.022, 1.48749),  # 1
        (198.129, d2, None),
        (27.829, 1.4, 1.834),
        (7.414, 4.134, None),
        (-43.539, 1.3, 1.788),  # 5
        (16.76, 0.37, None),
        (13.247, 3.2, 1.80518),
        (365.546, d8, None),
        (0.0, 10.0, 1.51633),
        (0.0, 1.0, None),  # 10
        (0.0, d11, None),
        (9.457, 2.973, 1.48749),
        (-65.344, 0.102, None),
        (9.746, 2.661, 1.48749),
        (-811.908, 1.2, 1.84666),  # 15
        (17.006, 1.464, None),
        (25.0, 1.3, 1.6691),
        (12.326, 7.321, None),
        (54.145, 2.0, 1.80518),
        (-323.292, d20, None),  # 20
        (0.0, 3.79, 1.51633),
        (0.0, d22, None),  # 22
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
