"""Lithography lens with a very wide field for 158 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 55.2615  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.71565e-08, -7.39567e-13, 2.31594e-17, 4.45225e-22, -7.18557e-26, 3.76048e-30),
    12: (0.0, -2.34467e-08, -3.72976e-14, 1.30251e-17, 2.97746e-22, -2.33469e-26, 3.52366e-31),
    15: (0.0, -2.26925e-08, 2.75024e-12, 3.94054e-16, 2.49115e-20, -2.78491e-24, 2.20171e-28),
    21: (0.0, -3.82569e-08, 7.26765e-13, -5.48081e-17, 1.67564e-21, -7.84329e-26, 3.45289e-31),
    29: (0.0, -8.5191e-09, 6.22456e-14, -1.06075e-18, -1.48912e-23, 3.08241e-28, 6.15126e-34),
    41: (0.0, 2.99126e-08, -2.0808e-13, 1.23353e-17, 9.39268e-23, -3.49001e-27, 4.33883e-31),
    43: (0.0, -1.36725e-07, -1.96775e-11, -2.82153e-15, -1.38257e-19, 1.66066e-22, -1.34566e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (203.0634, 22.9288, 1.559307),  # 1
    (199.9239, 49.3188, None),
    (-215.732, 15.0, 1.559307),
    (371.7575, 27.3186, None),
    (912.6283, 57.3547, 1.559307),  # 5
    (-247.809, 1.0, None),
    (558.9117, 46.7777, 1.559307),
    (-617.466, 1.0, None),
    (381.3538, 40.1313, 1.559307),
    (-4542.91, 1.0, None),  # 10
    (309.0622, 37.6538, 1.559307),
    (1204.428, 69.8932, None),
    (-1083.21, 15.0, 1.559307),
    (319.4939, 20.2882, None),
    (-212.922, 15.0, 1.559307),  # 15
    (235.9633, 22.7588, None),
    (-173.875, 17.2332, 1.559307),
    (-1383.31, 33.4159, None),
    (-86.1837, 29.529, 1.559307),
    (-2785.75, 5.6339, None),  # 20
    (-1834.53, 41.1324, 1.559307),
    (-181.377, 1.0, None),
    (-983.093, 35.5918, 1.559307),
    (-274.754, 1.0, None),
    (675.8655, 45.6297, 1.559307),  # 25
    (-545.95, 1.0, None),
    (1037.084, 45.9523, 1.559307),
    (-425.488, 10.1195, None),
    (-344.487, 24.0, 1.559307),
    (-309.345, 13.2895, None),  # 30
    (-571.263, 24.106, 1.559307),
    (642.3624, 14.0052, None),
    (0.0, 85.5617, None),
    (382.7332, 30.9825, 1.559307),
    (1205.531, 45.9745, None),  # 35
    (264.7526, 45.6332, 1.559307),
    (1271.125, 1.8488, None),
    (221.5366, 36.3877, 1.559307),
    (453.4555, 1.6413, None),
    (176.9154, 38.1695, 1.559307),  # 40
    (534.2537, 71.1243, None),
    (132.3848, 17.7337, 1.559307),
    (185.7697, 9.6193, None),
    (-597.776, 15.0, 1.559307),
    (-3757.74, 10.0, None),  # 45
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
