"""Zoom lens, 11 elements, 37 to 100 mm, f/5.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (2.0, 14.909, 7.651692),
    2: (6.951, 8.239, 26.82323),
    3: (18.645, 2.528, 41.03619),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, 4.8419e-05, -2.097e-07, 3.5563e-09, -2.2868e-11, 2.0713e-13),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (49.17, 1.5, 1.84666),  # 1
        (30.506, 2.8, 1.5168),
        (108.846, 0.15, None),
        (18.317, 3.2, 1.5168),
        (43.207, d5, None),  # 5
        (-21.905, 1.0, 1.7725),
        (10.811, 0.1, None),
        (12.722, 1.4, 1.80518),
        (412.402, 3.5, None),
        (47.403, 1.5, 1.51728),  # 10
        (-20.724, 0.197, None),
        (-44.823, 1.0, 1.8335),
        (79.857, 0.15, None),
        (39.586, 3.3, 1.6968),
        (-18.541, d15, None),  # 15
        (-20.383, 2.3, 1.5834),
        (-17.537, 2.0, None),
        (-12.354, 1.1, 1.7545),
        (50.16, 2.7, 1.80741),
        (-80.067, d20, None),  # 20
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
