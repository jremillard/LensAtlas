"""US6509937B1: projection television lens, 74.677 mm, F/1.2, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12
    1: (770.45, 26.612, 0.0),
    2: (915.5, 25.831, 0.0),
    3: (712.18, 27.0, -0.025179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5145e-06, -2.0811e-09, -1.9064e-13, 3.8499e-16, 1.6854e-19, -9.5812e-23),
    2: (0.0, 2.7224e-08, -1.7048e-09, -1.2566e-13, 4.3077e-16, 5.0326e-19, -2.7442e-22),
    5: (0.0, -5.2359e-07, 9.4403e-10, -2.7339e-14, -4.1308e-16, -4.535e-20, 2.699e-22),
    6: (0.0, -2.3663e-06, -1.593e-10, -3.1503e-14, -2.5184e-17, 1.3552e-19, 1.547e-22),
    7: (0.0, -1.3635e-06, -1.7295e-09, 4.4646e-12, -3.5118e-15, 2.812e-18, -1.0821e-21),
    8: (0.0, 3.2121e-08, 3.1334e-09, -5.4024e-12, 9.7413e-15, -6.2576e-18, 1.4586e-21),
    9: (0.0, -5.3306e-06, 1.375e-08, -2.9334e-11, 3.4052e-14, -2.0536e-17, 4.8963e-21),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (64.617, 9.0, 1.49378),  # 1
        (74.6737, 13.24561, None),
        (102.673, 19.0, 1.64127),
        (-102.673, 2.49646, None),
        (213.9182, 9.0, 1.49378),  # 5
        (238.4175, 8.79245, None),
        (-600.3131, 8.0, 1.49378),
        (-99.9159, d8, None),
        (-43.6553, 2.8, 1.49378),
        (-42.8, 11.5, 1.43703),  # 10
        (0.0, 14.1, 1.56231),
        (-350.0, d12, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
