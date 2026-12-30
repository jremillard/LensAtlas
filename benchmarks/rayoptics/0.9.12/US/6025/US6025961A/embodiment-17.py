"""Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.42 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (10.262, 1.5, 2.82842),
    2: (4.257, 4.102, 2.827698),
    3: (0.8, 8.597, 2.824245),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0013393, -5.605e-05, 0.0, 0.0),
    3: (0.0, -0.0041114, 3.5997e-06, 2.2144e-05, 1.6562e-07),
    4: (0.0, -0.004372, 7.1031e-06, 0.0, 0.0),
    6: (0.0, -0.00059316, -2.0585e-05, 6.8505e-06, -4.7182e-07),
    10: (0.0, 0.0036683, 0.00021833, -6.2222e-06, 4.8613e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (30.744, 1.5, 1.7725),  # 1
        (3.062, 2.0, None),
        (194.671, 1.0, 1.84666),
        (-20.325, d4, None),
        (0.0, 0.2, None),  # 5
        (4.219, 5.0, 1.58913),
        (-3.288, 0.5, 1.80741),
        (-18.626, 0.56, None),
        (19.998, 1.0, 1.48749),
        (-43.337, d10, None),  # 10
        (0.0, 2.85, 1.54426),
        (0.0, d12, None),  # 12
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
