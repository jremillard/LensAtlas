"""Infrared zoom lens, 4 elements, 14.03 to 39.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 10600.0  # nm
STOP = 5
EPD = 0.7  # no value depends on it

POSITIONS = {  # d2, d4, d6, d8, d10
    1: (7.031, 25.682, 14.922, 1.538, 17.992),
    2: (20.72, 11.992, 14.925, 1.536, 17.992),
}

ASPHERES = {  # surface: K, A4, A6
    2: (-100.0105, 1.50195e-06, -8.31787e-10),
    3: (100.0613, -1.39398e-05, 2.43275e-07),
    4: (-24.7708, -1.21623e-05, 2.17607e-07),
    5: (-8.8898, 2.41128e-05, -4.47147e-07),
    6: (-2.7871, -3.65234e-05, -2.84591e-07),
    8: (100.0822, 2.87785e-06, -1.85662e-08),
}  # fmt: skip


def rows(d2, d4, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (81.0, 5.0, 4.0032),  # 1
        (206.6764, d2, None),
        (-121.4551, 2.0, 4.0032),
        (55.3578, d4, None),
        (25.9574, 3.0, 4.0032),  # 5
        (32.1012, d6, None),
        (49.0, 3.0, 4.0032),
        (130.7745, d8, None),
        (0.0, 1.0, 4.0032),
        (0.0, d10, None),  # 10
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
