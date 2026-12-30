"""Projection lens for a television tube, 119.1 mm, F/1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1379.227  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.3652e-07, -4.4531e-11, 5.4941e-15, 3.7264e-19, -3.7508e-22, 5.7601e-26),
    2: (0.0, 5.5034e-07, -5.8945e-12, -6.4833e-15, 5.7314e-18, -1.5632e-21, 1.626e-25),
    11: (0.0, 1.2099e-06, -9.9835e-11, -2.2009e-14, 1.7607e-19, 8.0463e-22, -1.5432e-25),
    12: (0.0, 1.408e-06, -2.7101e-11, -4.6786e-14, 9.4502e-18, -1.8109e-21, -1.0423e-26),
    13: (0.0, -1.1307e-06, 6.5998e-10, -1.7435e-13, -1.8313e-17, 2.0247e-20, -3.1834e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-105.5751, 8.37, 1.49354),  # 1
    (-672.309, 0.5, None),
    (146.2882, 31.28, 1.66152),
    (-146.2882, 10.94176, None),
    (-177.6879, 6.27, 1.76168),  # 5
    (159.6634, 0.077, None),
    (160.7283, 20.82, 1.64129),
    (-275.5658, 0.2, None),
    (104.2756, 31.11, 1.51872),
    (-203.4184, 7.927, None),  # 10
    (-130.6706, 9.41, 1.49354),
    (-171.7183, 75.09294, None),
    (-60.3931, 5.0, 1.49354),
    (-64.0, 6.0, 1.439),
    (0.0, 11.0, 1.537),  # 15
    (0.0, -0.00323, None),  # 16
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
