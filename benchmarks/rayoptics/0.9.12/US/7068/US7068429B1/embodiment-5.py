"""Zoom lens, 12 elements, 6.33 to 17.89 mm, f/3.57 to 3.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d19, d26
    1: (1.0, 12.67, 1.5, -0.025307),
    2: (8.59, 2.07, 4.52, -0.043182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.4701421, -9.4696061e-06, 7.7149278e-07, 5.374223e-07, -4.401071e-09),
    16: (6.33000000001e-05, 0.00015265145, 1.9396765e-06, 3.0743834e-07, 1.1636543e-08),
    23: (0.107337, -0.0006687598, 4.1585122e-06, 8.9884313e-09, 9.1306481e-09),
    24: (-0.2595478, -6.9988517e-05, -1.9798874e-06, 7.4423487e-07, -1.9944328e-08),
}  # fmt: skip


def rows(d8, d13, d19, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-142.7206, 0.8, 1.92286),  # 1
        (15.0, 2.73, None),
        (0.0, 9.5, 1.83481),
        (0.0, 0.1, None),
        (50.7492, 3.25, 1.62041),  # 5
        (-19.0891, 0.1, None),
        (19.802, 2.6, 1.72916),
        (-200.0468, d8, None),
        (-35.0024, 0.6, 1.883),
        (9.1703, 1.2, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (9.0446, 1.81, 1.84666),
        (290.6786, d13, None),
        (0.0, 0.5, None),
        (7.0645, 1.75, 1.68893),  # 15
        (-36.764, 2.0, None),
        (8.6263, 2.14, 1.5168),
        (-11.9525, 0.6, 1.92286),
        (5.161, d19, None),
        (8.7388, 0.6, 1.92286),  # 20
        (7.2544, 2.51, 1.51823),
        (-83.3725, 0.87, None),
        (-11.7244, 1.53, 1.56865),
        (-7.2262, 7.04, None),
        (0.0, 1.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
