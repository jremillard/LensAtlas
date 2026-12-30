"""Zoom lens, 5 elements, 23.2 to 65.8 mm, f/5.65 to 9.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (1.78, 6.84, 6.109778),
    2: (6.31, 2.87, 19.71369),
    3: (8.72, 1.04, 33.33664),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -0.000243566, -1.15628e-05, 1.3494e-06, -1.10788e-07, 4.26097e-09),
    9: (0.0, 0.000276814, -1.02959e-05, -1.90791e-07, 1.88233e-08, -2.36885e-10),
    10: (0.4141, 0.000287997, -1.839e-05, 8.20155e-07, -2.0684e-08, 2.32144e-10),
    11: (0.0, -0.000269107, 1.67897e-06, -6.58432e-09, 3.78077e-12, 6.84082e-14),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-22.468, 0.9, 1.847616),  # 1
        (-38.025, 0.1, None),
        (11.944, 2.7, 1.48749),
        (-504.814, d4, None),
        (0.0, 0.6, None),  # 5
        (-9.182, 0.71, 1.48749),
        (-11.987, 1.55, None),
        (85.452, 5.0, 1.48749),
        (-8.495, d9, None),
        (-8.929, 2.53, 1.490781),  # 10
        (20.059, d11, None),  # 11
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
