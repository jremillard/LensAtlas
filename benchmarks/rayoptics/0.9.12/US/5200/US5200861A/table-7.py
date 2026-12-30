"""Wide-angle projection lens with even light, 35.1 mm, F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 866.7622  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.4252e-05, 2.3179e-07, -5.7427e-09, 9.4245e-11, -6.338e-13, 1.691e-15),
    2: (0.0, 1.7694e-05, 7.1347e-08, 4.8122e-09, 4.703e-11, -1.7779e-12, 1.4207e-14),
    4: (0.0, -1.7694e-05, -7.1347e-08, -4.8122e-09, -4.703e-11, 1.7779e-12, -1.4207e-14),
    5: (0.0, -2.4252e-05, -2.3179e-07, 5.7427e-09, -9.4245e-11, 6.338e-13, -1.691e-15),
    11: (0.0, -5.7691e-06, 2.8971e-09, -2.9776e-11, -3.7266e-16, 1.1129e-17, 3.6784e-21),
    12: (0.0, 9.3177e-06, -2.4644e-08, 1.4005e-11, -1.9233e-14, -2.064e-17, 5.8652e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.2577, 5.0, 1.49354),  # 1
    (12.5376, 8.1, None),
    (0.0, 8.1547, None),
    (-12.5376, 5.0, 1.49354),
    (-18.2577, 0.5, None),  # 5
    (-127.09, 7.0, 1.68081),
    (-31.8976, 12.9715, None),
    (83.6127, 2.0, 1.81264),
    (29.8873, 20.0, 1.6966),
    (-97.2503, 14.3655, None),  # 10
    (28.8041, 10.0, 1.49354),
    (52.9289, 18.0283, None),
    (0.0, 5.0, 1.52458),
    (0.0, 0.1794, None),  # 14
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
