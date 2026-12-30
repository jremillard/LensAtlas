"""Projection lens, 8 elements, 175.4 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 5275.18  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, -2.251e-08, 1.125e-11, -7.886e-15, 6.228e-19),
    6: (-0.1473, 4.705e-08, 1.871e-11, -9.903e-15, 1.054e-18),
    12: (-10.9, -7.093e-09, -3.989e-12, -8.666e-15, 7.785e-20),
    13: (47.68, 9.387e-08, -2.129e-11, -2.33e-15, 3.893e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (136.255, 25.7, 1.62286),  # 1
    (211.484, 3.56, None),
    (169.503, 5.0, 1.73432),
    (112.869, 9.0, None),
    (116.966, 30.7, 1.49354),  # 5
    (135.009, 43.6, None),
    (143.609, 44.0, 1.62286),
    (-119.016, 7.0, 1.81265),
    (-179.411, 6.0, None),
    (135.4, 10.0, 1.73432),  # 10
    (112.605, 22.5, None),
    (562.17, 22.0, 1.49354),
    (-642.0, 39.74, None),
    (-80.551, 7.0, 1.62409),
    (0.0, 21.0, 1.4349),  # 15
    (0.0, 7.0, 1.53604),
    (0.0, -0.0009178146, None),  # 17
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
out["m"] = abs(magnification(lens))
print(json.dumps(out))
