"""Projection lens for display panels, 436 nm, 1.25 times larger, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 90.538  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.732651e-10, 8.978816e-14, 6.67687e-19, 2.1087e-23),
    13: (0.0, 3.987781e-08, 6.882497e-13, -3.270833e-17, -1.827952e-20),
    27: (0.0, -1.383683e-08, -4.200987e-13, -4.907919e-18, -1.233173e-23),
    34: (0.0, 6.89223e-08, 5.467352e-12, 1.616376e-16, 2.002978e-20),
    47: (0.0, -7.437008e-09, 7.059486e-14, 1.729433e-18, -6.31566e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2173.919, 17.0, 1.603377),  # 1
    (415.839, 49.2, None),
    (-10081.321, 26.766, 1.594224),
    (-328.287, 10.248, None),
    (1129.412, 28.656, 1.594224),  # 5
    (-308.478, 2.981, None),
    (347.593, 20.835, 1.594224),
    (30560.909, 9.47, None),
    (192.586, 28.028, 1.594224),
    (600.221, 21.523, 1.603377),  # 10
    (113.162, 42.174, None),
    (-1287.217, 17.646, 1.603377),
    (201.828, 24.439, None),
    (-230.109, 18.46, 1.594224),
    (129.305, 38.186, 1.603377),  # 15
    (-310.734, 7.182, None),
    (302.807, 25.115, 1.480884),
    (-190.854, 4.421, None),
    (340.589, 19.913, 1.480884),
    (-219.421, 3.874, None),  # 20
    (-181.985, 15.0, 1.603377),
    (160.986, 81.067, None),
    (-141.832, 15.077, 1.603377),
    (-271.52, 12.534, None),
    (892.494, 23.757, 1.480884),  # 25
    (-165.761, 16.728, None),
    (641.696, 18.838, 1.480884),
    (-315.023, 0.152, None),
    (287.866, 21.464, 1.480884),
    (4039.331, 3.404, None),  # 30
    (191.617, 37.59, 1.603377),
    (-258.209, 22.761, 1.594224),
    (130.065, 41.379, None),
    (-429.13, 12.144, 1.603377),
    (941.156, 61.542, None),  # 35
    (-105.3, 24.184, 1.603377),
    (-3332.376, 27.927, 1.594224),
    (-183.797, 14.302, None),
    (-113.095, 33.829, 1.603377),
    (-6034.0, 0.1, None),  # 40
    (4882.455, 41.773, 1.594224),
    (-231.974, 0.1, None),
    (784.515, 28.037, 1.594224),
    (-400.816, 0.1, None),
    (259.744, 24.506, 1.594224),  # 45
    (1013.135, 48.052, None),
    (-991.262, 20.0, 1.603377),
    (-5753.507, 96.998, None),  # 48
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
