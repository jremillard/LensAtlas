"""Zoom lens, 11 elements, 39.3 to 155.03 mm, f/4.5 to 12.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19
    1: (3.78, 16.14, 9.470404),
    2: (20.36, 5.27, 51.170576),
    3: (26.15, 2.3, 80.976568),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 5.3171e-05, -4.9306e-08, 1.2487e-09),
    15: (0.0, 3.2913e-05, -5.5594e-08, 1.5056e-09),
}  # fmt: skip


def rows(d5, d14, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-33.25, 1.5, 1.7432),  # 1
        (51.818, 4.45, 1.48749),
        (-24.388, 0.1, None),
        (31.558, 2.75, 1.48749),
        (-615.329, d5, None),  # 5
        (-15.318, 1.5, 1.83481),
        (15.615, 2.89, 1.84666),
        (110.104, 0.1, None),
        (21.365, 2.6, 1.84666),
        (13.064, 2.58, 1.60311),  # 10
        (-44.36, 0.1, None),
        (68.934, 2.73, 1.58913),
        (-18.182, 1.0, None),
        (0.0, d14, None),
        (-51.265, 2.06, 1.58547),  # 15
        (-27.117, 5.3, None),
        (-13.55, 1.5, 1.804),
        (62.887, 2.38, 1.80518),
        (-273.833, d19, None),  # 19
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
