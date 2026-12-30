"""Zoom lens, 13 elements, 9.064 to 53.524 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d11, d17, d24
    1: (1.5, 26.6714, 8.3126, 12.13448),
    2: (15.6062, 12.5812, 6.1842, 14.25367),
    3: (26.2099, 2.0017, 9.0885, 11.32941),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.9067e-05, -7.8629e-08, -3.4758e-10),
    18: (0.0, -0.00010508, -2.5859e-07, -2.6124e-09),
}  # fmt: skip


def rows(d5, d11, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (57.585, 1.8, 1.84281),  # 1
        (38.3498, 5.3, 1.6052),
        (-281.742, 0.1, None),
        (32.2623, 3.8008, 1.49845),
        (81.4762, d5, None),  # 5
        (-2087.8956, 1.0, 1.62032),
        (11.3242, 4.4098, None),
        (-18.7185, 1.0, 1.62032),
        (50.6768, 0.2, None),
        (26.2139, 2.4112, 1.84281),  # 10
        (111.5478, d11, None),
        (0.0, 1.0, None),
        (21.8683, 2.0, 1.64254),
        (55.1948, 0.1, None),
        (12.506, 2.8104, 1.64254),  # 15
        (-175.4794, 0.9, 1.63004),
        (13.9236, d17, None),
        (24.9577, 3.0, 1.69979),
        (-18.4983, 0.8039, 1.67158),
        (67.7348, 0.1, None),  # 20
        (17.8726, 2.2093, 1.65425),
        (-35.6769, 0.1, None),
        (21.0041, 1.62, 1.63004),
        (9.6502, d24, None),  # 24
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
