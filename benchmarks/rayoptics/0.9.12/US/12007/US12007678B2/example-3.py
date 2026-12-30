"""Projection lens with an image inside, 25 elements, -11.2 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.56  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-119.7103, 0.0001366428, -6.430187e-07, -1.558731e-08, 1.020358e-10, 2.651448e-12, -1.815337e-14, -7.192103e-17, 1.889734e-19, 5.379147e-22, -5.571374e-23, 1.151431e-24, 1.403591e-26, -1.427416e-28, 6.741919e-31, -1.137267e-32, 8.28762e-35, 0.0, 0.0),
    2: (1.9244, 0.0001861998, -5.392909e-07, -2.183333e-08, -1.786044e-10, 6.967365e-13, 9.821237e-15, 9.828223e-16, -3.650778e-18, 1.015785e-19, -2.949327e-21, -3.430402e-23, 1.663389e-25, 1.036457e-26, -5.85299e-29, -1.134273e-31, -6.691283e-35, 0.0, 0.0),
    25: (0.0, 0.0, 2.424794e-06, 0.0, -2.348936e-09, 0.0, -5.616765e-13, 0.0, 1.123729e-15, 0.0, -1.569325e-18, 0.0, 1.095975e-21, 0.0, -1.716377e-25, 0.0, -4.181907e-29, 0.0, 5.564477e-33),
    26: (0.0, 0.0, 4.501771e-06, 0.0, -2.769279e-09, 0.0, -2.504772e-13, 0.0, 1.230737e-16, 0.0, 8.374809e-21, 0.0, 1.249824e-22, 0.0, 2.577756e-26, 0.0, -3.943275e-29, 0.0, 6.609295e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-152.638, 7.5, 1.50919),  # 1
    (153.159, 15.71, None),
    (108.434, 3.86, 1.83481),
    (42.98, 19.25, None),
    (169.605, 3.23, 1.83481),  # 5
    (39.955, 21.74, None),
    (-68.261, 2.84, 1.497),
    (129.38, 32.04, None),
    (338.251, 10.53, 1.883),
    (-116.357, 0.17, None),  # 10
    (137.829, 9.57, 1.883),
    (1447.203, 66.88, None),
    (101.352, 9.57, 1.618),
    (-65.049, 7.69, None),
    (-46.581, 2.0, 1.738),  # 15
    (164.386, 3.95, None),
    (-123.147, 2.6, 1.86966),
    (171.915, 2.96, None),
    (320.92, 14.87, 1.497),
    (-50.43, 3.72, None),  # 20
    (333.821, 14.05, 1.437),
    (-69.817, 0.47, None),
    (-183.974, 4.9, 1.437),
    (-96.826, 0.46, None),
    (2256.117, 7.4, 1.58699),  # 25
    (-128.97, 165.86, None),
    (-1009.561, 11.94, 1.83481),
    (-130.114, 50.09, None),
    (-187.282, 11.0, 1.738),
    (149.102, 9.21, None),  # 30
    (-546.981, 10.9, 1.83481),
    (-95.324, 61.58, None),
    (-114.486, 8.94, 1.437),
    (-75.872, 116.94, None),
    (0.0, 14.77, None),  # 35
    (1155.479, 3.3, 1.48749),
    (-300.335, 17.32, None),
    (143.824, 13.5, 1.437),
    (-80.152, 4.19, None),
    (-72.98, 2.0, 1.738),  # 40
    (492.227, 12.27, None),
    (56.409, 11.49, 1.437),
    (-413.987, 0.62, None),
    (-276.257, 3.25, 1.738),
    (69.14, 12.34, None),  # 45
    (458.239, 8.45, 1.437),
    (-128.75, 8.0, None),
    (210.805, 3.89, 1.86966),
    (919.839, 19.59, None),
    (-500.433, 6.66, 1.86966),  # 50
    (-115.241, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 37.75, None),  # 53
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
