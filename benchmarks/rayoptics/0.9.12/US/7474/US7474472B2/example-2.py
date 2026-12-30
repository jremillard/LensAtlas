"""Zoom lens, 6 elements, 7.89 to 22.74 mm, f/1.84 to 3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (17.52, 6.12, 3.22),
    2: (8.34, 11.18, 2.52),
    3: (1.3, 20.44, 1.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.139, 2.02421e-05, -9.60379e-07, 1.58142e-08, 0.0, 0.0),
    2: (-0.491, -0.000125226, -2.13739e-06, 7.45918e-08, -1.10786e-09, 9.55589e-12),
    6: (-0.367, -0.000110084, -2.26216e-06, 7.28014e-08, -4.77178e-10, 0.0),
    7: (-9.634, 9.98274e-05, -2.11753e-06, 9.22826e-08, -7.79379e-10, 0.0),
    12: (-1.098, 0.00068267, -3.32068e-05, 1.3259e-06, -2.29769e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-24.369, 0.85, 1.7432),  # 1
        (9.86, 2.17, None),
        (23.496, 2.4, 2.0033),
        (-235.853, d4, None),
        (0.0, 0.0, None),  # 5
        (7.7, 2.8, 1.59201),
        (-37.265, 0.1, None),
        (9.047, 2.4, 1.883),
        (52.604, 0.5, 1.78472),
        (4.574, d10, None),  # 10
        (171.626, 2.3, 1.52542),
        (-11.651, d12, None),
        (0.0, 0.74, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 1.0, None),  # 16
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
