"""Zoom lens, 9 elements, 38 to 90 mm, f/4 to 7.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d12, d17
    1: (4.693, 12.101, 9.034283),
    2: (10.344, 6.45, 23.2929),
    3: (14.688, 2.106, 44.62181),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 7.072e-05, 5.5535e-07, -1.001e-08, -1.0004e-10),
    14: (0.0, -5.1377e-05, -1.1688e-07, 2.4779e-10, 0.0),
}  # fmt: skip


def rows(d3, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (14.5863, 1.0989, 1.72151),  # 1
        (11.5034, 2.9786, 1.51821),
        (30.2408, d3, None),
        (0.0, 1.6588, None),
        (-10.5855, 1.0272, 1.8061),  # 5
        (-26.6139, 0.0997, None),
        (18.1864, 1.0776, 1.72825),
        (16.075, 0.5992, None),
        (49.7734, 2.418, 1.56384),
        (-11.7145, 0.1994, None),  # 10
        (-36.4049, 1.2383, 1.8061),
        (-22.0972, d12, None),
        (-18.7079, 2.3995, 1.50137),
        (-26.4644, 1.13, None),
        (-17.1323, 0.8497, 1.51821),  # 15
        (73.0838, 1.3998, 1.6727),
        (110.9606, d17, None),  # 17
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
