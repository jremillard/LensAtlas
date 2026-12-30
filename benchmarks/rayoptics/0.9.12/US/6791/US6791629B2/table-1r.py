"""US6791629B2: projection television lens for the red tube, 77.424 mm, F/1.24, table 1R. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 643.8  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d13
    1: (767.24, 27.737, -0.00022718),
    2: (828.41, 27.316, -0.0002349),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.606e-06, -2.4391e-09, -1.4654e-12, 2.3224e-15, -8.4118e-19, 8.7791e-23),
    2: (0.0, -7.4115e-07, -3.1537e-09, 1.2078e-13, 1.1316e-15, -2.6881e-19, -2.6357e-23),
    8: (0.0, -2.3299e-06, 2.4195e-09, -5.81e-12, 4.449e-15, 1.6512e-19, -1.0406e-21),
    9: (0.0, -3.7383e-07, -3.6568e-10, 1.5762e-12, -4.6043e-15, 5.9384e-18, -2.498e-21),
    10: (0.0, -6.8201e-07, 1.0829e-08, -2.7016e-11, 3.6582e-14, -2.4083e-17, 6.3287e-21),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (51.508, 5.0, 1.4896),  # 1
        (55.0776, 16.91225, None),
        (0.0, 7.5, None),
        (66.567, 21.0, 1.58666),
        (-172.3992, -4.27, None),  # 5
        (0.0, 15.33055, None),
        (0.0, 8.67071, None),
        (-581.3852, 7.3, 1.4896),
        (-84.6132, d9, None),
        (-37.2527, 4.0, 1.4896),  # 10
        (-44.0, 9.0, 1.43315),
        (0.0, 14.1, 1.55755),
        (-350.0, d13, None),  # 13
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
print(json.dumps(out))
