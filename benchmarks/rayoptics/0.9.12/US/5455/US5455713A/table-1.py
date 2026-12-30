"""Projection lens for a television tube, 130.4 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4701.863  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 6.2371e-07, -1.5969e-10, 3.9741e-14, -5.9196e-18, 3.7647e-22, 4.0733e-28),
    2: (0.0, 7.7608e-07, -1.427e-10, 3.9892e-14, -5.5063e-18, 1.2298e-22, 4.3088e-26),
    11: (0.0, 4.3194e-07, -2.7826e-11, 1.6666e-14, -1.5625e-17, 3.4447e-21, -5.1785e-25),
    12: (0.0, 6.1134e-07, 7.3788e-11, -7.0154e-14, 3.0483e-17, -9.7051e-21, 8.0774e-25),
    13: (0.0, -4.6426e-07, 4.2269e-10, -1.8385e-13, 3.4991e-17, 2.7468e-21, -1.4407e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-121.7737, 8.37, 1.49354),  # 1
    (-1029.327, 3.34, None),
    (141.6387, 23.37, 1.66152),
    (-382.5782, 19.19539, None),
    (-4688.8472, 6.27, 1.76859),  # 5
    (114.4127, 0.06, None),
    (114.7817, 21.33, 1.61521),
    (-1160.696, 0.15, None),
    (105.238, 27.8, 1.51872),
    (-233.0829, 14.05866, None),  # 10
    (-272.303, 10.0, 1.49354),
    (-245.4825, 63.06959, None),
    (-59.1165, 5.0, 1.49354),
    (-66.0, 13.0, 1.443),
    (0.0, 7.0, 1.537),  # 15
    (0.0, -0.00461, None),  # 16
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
