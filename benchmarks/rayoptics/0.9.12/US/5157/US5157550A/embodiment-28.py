"""Vari-focal lens, 6 elements, 7 to 21 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d7, d10, d11
    1: (29.833, 0.6, 0.8, 19.13612),
    2: (13.843, 10.846, 6.544, 19.13624),
    3: (2.994, 10.21, 18.029, 19.13659),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.00010633, 1.4749e-06),
    5: (0.0, 3.9726e-05, -5.9156e-07),
    8: (0.0, -9.5359e-06, 1.3027e-07),
}  # fmt: skip


def rows(d5, d7, d10, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (16.8825, 1.0, 1.72916),  # 1
        (7.4074, 4.6, None),
        (-38.8946, 1.0, 1.7725),
        (28.4674, 2.4, 1.80518),
        (-101.6261, d5, None),  # 5
        (26.6577, 2.8, 1.65844),
        (-661.1244, d7, None),
        (24.5819, 1.0, 1.80518),
        (10.905, 6.0, 1.6968),
        (-41.2706, d10, None),  # 10
        (0.0, d11, None),  # 11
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
