"""Zoom lens, 14 elements, 7.27 to 34.9 mm, f/2.4 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d12, d13, d18, d21, d24
    1: (0.56078, 26.11792, 7.32085, 3.26737, 2.57946, 1.20788),
    2: (12.6173, 11.29236, 0.89591, 6.51304, 3.15765, 3.49336),
    3: (28.38006, 1.6, 0.8, 10.81004, 5.84548, 3.63927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -6.7746e-05, -1.4541e-07, -2.4739e-09, -1.7304e-11),
    14: (0.0, 9.9017e-06, 8.1793e-07, -1.0604e-08, 1.4797e-10),
    15: (0.0, 7.5716e-05, 8.1779e-07, -6.934e-09, 1.3677e-10),
}  # fmt: skip


def rows(d5, d12, d13, d18, d21, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (64.6139, 2.3, 1.84666),  # 1
        (44.6075, 4.4786, 1.72916),
        (139.8235, 0.2, None),
        (54.6768, 3.6987, 1.48749),
        (424.5002, d5, None),  # 5
        (125.5236, 1.7, 1.7725),
        (10.8001, 4.2447, None),
        (29.7557, 1.5, 1.48749),
        (13.3352, 4.9094, None),
        (-21.4004, 1.0, 1.497),  # 10
        (20.1217, 4.2899, 1.834),
        (-56.7651, d12, None),
        (0.0, d13, None),
        (16.0065, 4.0, 1.6935),
        (-335.7378, 5.0507, None),  # 15
        (67.2996, 1.0, 1.84666),
        (11.5559, 4.3144, 1.497),
        (-19.7596, d18, None),
        (20.3691, 4.0249, 1.84666),
        (-13.0853, 1.0, 1.801),  # 20
        (9.4645, d21, None),
        (10.3538, 4.3519, 1.497),
        (-25.4846, 1.7726, 1.84666),
        (-162.1488, d24, None),
        (0.0, 1.2, 1.51633),  # 25
        (0.0, 1.6, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 29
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
