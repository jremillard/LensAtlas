"""Lithography lens with a very wide field for 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 51.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.40666e-08, -3.20328e-14, -8.86363e-18, 3.77243e-21, -4.03299e-25),
    13: (0.0, -1.15164e-08, -1.29368e-13, 1.53108e-18, -4.0082e-23, 8.93904e-27),
    25: (0.0, -6.10648e-08, 5.2501e-12, -5.04609e-17, -6.96687e-21, 2.72899e-25),
    27: (0.0, -5.58894e-08, -4.928e-12, -4.80602e-17, -6.23444e-21, -7.11183e-25),
    31: (0.0, -1.19246e-08, 4.35184e-13, -3.97771e-18, 2.05602e-22, -9.42057e-28),
    43: (0.0, -1.05535e-09, -9.24566e-14, -2.40759e-18, -1.53687e-22, 5.90155e-27),
    45: (0.0, -1.08578e-08, 1.30055e-12, -3.12792e-17, 5.26315e-22, -4.63864e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (213.222, 38.539, 1.560326),  # 1
    (-1490.37, 1.0, None),
    (438.51, 22.96, 1.560326),
    (-5521.85, 1.0, None),
    (333.571, 13.0, 1.560326),  # 5
    (177.45, 4.161, None),
    (199.366, 13.275, 1.560326),
    (138.57, 44.632, None),
    (-161.84, 13.0, 1.560326),
    (223.766, 44.902, None),  # 10
    (-143.814, 13.0, 1.560326),
    (-298.377, 1.704, None),
    (-334.582, 13.0, 1.560326),
    (-334.916, 11.743, None),
    (-4047.28, 57.701, 1.560326),  # 15
    (-201.085, 1.0, None),
    (-1435.55, 40.566, 1.560326),
    (-302.6, 21.438, None),
    (262.122, 54.652, 1.560326),
    (-11336.6, 1.0, None),  # 20
    (196.075, 53.198, 1.501455),
    (3379.244, 10.47, None),
    (369.741, 13.0, 1.560326),
    (153.333, 40.357, None),
    (-303.585, 13.0, 1.560326),  # 25
    (159.474, 35.089, None),
    (-234.626, 13.0, 1.560326),
    (270.159, 38.992, None),
    (-165.469, 35.787, 1.560326),
    (-196.726, 13.0, None),  # 30
    (-735.265, 37.631, 1.501455),
    (-216.484, 8.0, None),
    (0.0, 8.0, None),
    (-2040.79, 53.321, 1.560326),
    (-225.458, 6.842, None),  # 35
    (552.343, 57.58, 1.560326),
    (-414.088, 13.0, None),
    (-300.0, 27.0, 1.560326),
    (-1036.55, 16.153, None),
    (-1325.08, 46.394, 1.560326),  # 40
    (-376.256, 1.0, None),
    (300.0, 41.497, 1.560326),
    (454.03, 1.0, None),
    (185.557, 48.502, 1.560326),
    (970.728, 1.204, None),  # 45
    (374.033, 20.165, 1.560326),
    (120.058, 9.825, None),
    (144.788, 48.299, 1.501455),
    (100.193, 1.0, None),
    (74.978, 63.0, 1.501455),  # 50
    (412.784, 11.422, None),  # 51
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
