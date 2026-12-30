"""Wide-angle projection lens with even light, 31.8 mm, F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1104.977  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.5049e-05, -6.0329e-07, 7.1036e-09, 7.394e-11, -1.4417e-12, 7.115e-15),
    2: (0.0, 0.00011952, 6.5573e-07, -2.3267e-08, 1.5254e-09, -3.1105e-11, 2.5483e-13),
    4: (0.0, -0.00011952, -6.5573e-07, 2.3267e-08, -1.5254e-09, 3.1105e-11, -2.5483e-13),
    5: (0.0, -9.5049e-05, 6.0329e-07, -7.1036e-09, -7.394e-11, 1.4417e-12, -7.115e-15),
    9: (0.0, -8.2733e-06, 2.0516e-09, 1.3076e-11, -3.2641e-14, 2.7708e-17, -5.6395e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.3688, 7.0, 1.49354),  # 1
    (19.2931, 3.17, None),
    (0.0, 3.219, None),
    (-19.2931, 7.0, 1.49354),
    (-22.3688, 4.2083, None),  # 5
    (-30.6876, 2.0, 1.73432),
    (41.8645, 16.0, 1.59142),
    (-22.491, 0.2, None),
    (43.4151, 15.0, 1.49354),
    (-54.7325, 36.3263, None),  # 10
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
