"""US6791629B2: projection television lens, 76.832 mm, F/1.24, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d14
    1: (764.72, 25.453, -0.00016624),
    2: (825.16, 25.069, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.6427e-06, -2.432e-09, -1.5053e-12, 2.3008e-15, -8.4731e-19, 9.1176e-23),
    2: (0.0, -7.1469e-07, -3.1506e-09, 7.9027e-14, 1.1139e-15, -2.6303e-19, -2.8511e-23),
    9: (0.0, -2.3508e-06, 1.4105e-09, -6.3228e-12, 4.153e-15, -2.07e-19, -1.431e-21),
    10: (0.0, -7.8771e-07, -1.4709e-09, 1.1503e-12, -4.893e-15, 5.6562e-18, -2.6873e-21),
    11: (0.0, -2.1861e-06, 1.1653e-08, -2.6999e-11, 3.6009e-14, -2.4483e-17, 6.8304e-21),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (50.8103, 5.0, 1.49378),  # 1
        (52.5368, 10.16775, None),
        (0.0, 7.5, None),
        (67.73, 27.0, 1.5914),
        (-67.73, 5.0, 1.62408),  # 5
        (-119.2142, -6.13, None),
        (0.0, 14.43147, None),
        (0.0, 8.67071, None),
        (-318.9673, 7.3, 1.49378),
        (-83.1955, d10, None),  # 10
        (-36.9497, 4.0, 1.49378),
        (-43.0, 9.0, 1.4374),
        (0.0, 14.1, 1.56301),
        (-350.0, d14, None),  # 14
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
