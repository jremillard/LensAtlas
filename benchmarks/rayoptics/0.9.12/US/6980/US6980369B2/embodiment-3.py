"""Zoom lens, 4 elements, 2.24 to 4.47 mm, f/2.87 to 4.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d9, d12, d14
    1: (4.825, 0.85, 1.791, 0.991997),
    2: (2.455, 3.81, 1.201, 0.981684),
    3: (0.85, 5.616, 1.0, 0.967233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.163, 0.0005249683, -0.0001770215, 1.40082e-05, -1.039591e-06, -5.994064e-08),
    11: (0.0, 0.00033896, 3.1822e-05, 1.9647e-06, 1.6626e-07, 0.0),
    12: (0.0, 0.00645457, -0.00241503, 0.000458197, 7e-05, 0.0),
}  # fmt: skip


def rows(d5, d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (8.5, 1.5, 1.50914),  # 1
        (3.087, 2.0, None),
        (23.126, 5.0, 1.50914),
        (10.029, 0.23, None),
        (0.0, d5, None),  # 5
        (0.0, 0.15, None),
        (5.664, 1.5, 1.5168),
        (-5.664, 0.0, None),
        (0.0, d9, None),
        (0.0, 0.0, None),  # 10
        (7.233, 1.35, 1.50914),
        (-9.541, d12, None),
        (0.0, 0.9, 1.5168),
        (0.0, d14, None),  # 14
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
