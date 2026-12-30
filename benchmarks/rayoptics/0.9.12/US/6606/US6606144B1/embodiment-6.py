"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 63.74976  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    19: (0.0, 2.16518e-08, 1.09348e-12, 3.96907e-17, 1.7707e-21, 3.0135e-26, 7.48178e-30),
    33: (0.339337, 4.68446e-09, 3.23507e-12, -2.77057e-18, 4.5485e-21, -1.83005e-25, 1.21371e-29),
    36: (0.0, -1.70958e-08, 6.31731e-13, -3.15858e-17, 9.57027e-22, -2.98216e-26, -6.55478e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-384.26106, 15.0, 1.560326),  # 1
    (281.85126, 11.978853, None),
    (348.95782, 28.971808, 1.560326),
    (-344.97594, 1.0, None),
    (838.59364, 22.091944, 1.560326),  # 5
    (-491.36531, 1.0, None),
    (404.67369, 24.295064, 1.560326),
    (-747.5633, 1.0, None),
    (231.07842, 15.0, 1.560326),
    (134.40371, 10.555015, None),  # 10
    (220.98194, 31.018759, 1.560326),
    (-376.01279, 1.0, None),
    (-2565.43982, 31.29661, 1.560326),
    (150.78493, 21.342695, None),
    (-265.42164, 15.0, 1.560326),  # 15
    (205.74686, 22.633359, None),
    (-175.10057, 15.0, 1.560326),
    (384.28896, 26.307128, None),
    (-337.20967, 15.0, 1.560326),
    (-2665.09055, 11.89008, None),  # 20
    (-355.33094, 23.660088, 1.560326),
    (-212.64088, 1.0, None),
    (9025.03298, 37.428886, 1.560326),
    (-307.87323, 1.0, None),
    (-3478.34934, 35.232416, 1.560326),  # 25
    (-350.0, 1.0, None),
    (655.38208, 45.610359, 1.560326),
    (-513.31974, 1.0, None),
    (213.3262, 57.138993, 1.560326),
    (-4397.04839, 33.096623, None),  # 30
    (887.72778, 15.0, 1.560326),
    (161.65056, 57.435235, None),
    (-157.17781, 15.0, 1.560326),
    (219.87361, 32.15095, None),
    (-255.3912, 15.0, 1.560326),  # 35
    (-8581.78601, 11.40507, None),
    (-388.87067, 44.944016, 1.501455),
    (-218.37501, 1.0, None),
    (0.0, 14.244161, None),
    (2733.8701, 44.018422, 1.501455),  # 40
    (-283.88458, 1.0, None),
    (336.30525, 43.993297, 1.501455),
    (-1641.02052, 26.208757, None),
    (-305.07796, 25.0, 1.560326),
    (-428.53617, 9.225281, None),  # 45
    (704.67535, 38.550758, 1.560326),
    (-708.09492, 1.0, None),
    (210.28367, 39.284351, 1.501455),
    (533.77492, 1.0, None),
    (178.5076, 37.746739, 1.501455),  # 50
    (379.62268, 1.057673, None),
    (169.0125, 33.580626, 1.501455),
    (510.82832, 7.325751, None),
    (4574.64963, 50.0, 1.560326),
    (379.11421, 2.326181, None),  # 55
    (563.01655, 50.0, 1.560326),
    (-4692.22208, 11.204291, None),  # 57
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
