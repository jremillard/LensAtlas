"""Wide-angle lens, 10 elements, 0.791 mm, f/3.5909 to 3.6685. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.039  # no value depends on it

POSITIONS = {  # object distance, d7, d9
    1: (12.5, 0.23, 1.30502),
    2: (2.1, 1.06652, 0.4685),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.9776, -0.0088118, 0.068995, 0.0),
    8: (0.0, -0.00091674, 0.031219, -0.008505),
    10: (0.0, -0.010574, -0.060806, 0.0),
    11: (0.0, 0.0026851, -0.065815, 0.0),
    18: (0.0, 0.0090488, -0.011887, 0.0),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.25, 1.883),  # 1
        (0.8692, 0.588, None),
        (0.0, 0.4, 1.494),
        (0.0, 0.0878, None),
        (-9.0618, 0.25, 1.816),  # 5
        (1.0427, 0.7558, 1.80518),
        (17.0221, d7, None),
        (3.0758, 0.4338, 1.8061),
        (3.658, d9, None),
        (2.1247, 0.6051, 1.72916),  # 10
        (9.877, 0.1, None),
        (0.0, 0.1, None),
        (2.463, 0.3572, 1.74951),
        (0.9957, 1.5342, 1.497),
        (-4.3095, 0.4, None),  # 15
        (3.5884, 0.3, 1.834),
        (1.5227, 0.5851, 1.497),
        (-405.913, 0.6, None),
        (3.5202, 0.6, 1.53172),
        (0.0, 2.4, 1.51633),  # 20
        (0.0, 0.026, None),  # 21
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
