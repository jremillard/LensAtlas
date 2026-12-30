"""Wide-angle projection lens with even light, 35.1 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 868.0783  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.6425e-05, 1.1426e-07, -3.4005e-09, 9.5787e-11, -8.2815e-13, 2.809e-15),
    2: (0.0, 4.5128e-05, 2.2813e-07, -3.6849e-08, 1.098e-10, 9.6187e-12, -7.574e-14),
    4: (0.0, -4.5128e-05, -2.2913e-07, 3.6849e-08, -1.098e-10, -9.6187e-12, 7.754e-14),
    5: (0.0, -4.6425e-05, -1.1426e-07, 3.4005e-09, -9.5787e-11, 8.2815e-13, -2.809e-15),
    11: (0.0, -4.7487e-06, 4.276e-09, -5.3235e-13, -1.1185e-14, 1.9094e-17, -9.65e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.6797, 7.0, 1.49354),  # 1
    (12.7917, 6.48, None),
    (0.0, 3.5079, None),
    (-12.7917, 7.0, 1.49354),
    (-19.6797, 0.5, None),  # 5
    (-140.8208, 6.0, 1.74795),
    (-30.3776, 10.2111, None),
    (-353.9825, 2.0, 1.81265),
    (34.1227, 19.0, 1.51872),
    (-44.2173, 0.2, None),  # 10
    (52.4065, 14.0, 1.49354),
    (-75.7172, 37.032, None),  # 12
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
