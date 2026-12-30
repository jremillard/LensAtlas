"""Lithography lens with two pierced mirrors and two images for 157 nm, 5 times smaller, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 34.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    9: (0.0, -1.9059e-07, 5.2904e-10, -2.9602e-13, 2.9727e-16, -3.3981e-19, 3.3504e-23),
    18: (0.0, -2.7436e-07, -1.1707e-12, -1.1841e-14, 1.8131e-17, -7.5053e-21, 1.3749e-24),
    30: (0.0, 1.9405e-09, 9.5605e-14, -2.691e-17, 5.9514e-23, -7.7031e-26, 1.8364e-30),
    35: (0.0, 3.291e-09, 1.4964e-13, -1.2351e-17, 2.4844e-21, -1.9615e-25, 6.7644e-30),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (170.721, 15.0, 1.55971),  # 1
    (183.404, 70.512, None),
    (-88.583, 10.0, 1.55971),
    (-109.418, 0.097, None),
    (489.985, 31.998, 1.55971),  # 5
    (-223.861, 105.847, None),
    (211.214, 18.0, 1.55971),
    (1008.7, 132.111, None),
    (98.261, 7.0, 1.55971),
    (75.231, 9.337, None),  # 10
    (0.0, 6.429, None),
    (-105.403, 28.061, 1.55971),
    (-103.952, 1.0, None),
    (2546.4, 21.782, 1.55971),
    (-129.85, 1.0, None),  # 15
    (459.497, 25.167, 1.55971),
    (-117.119, 1.0, None),
    (76.297, 7.0, 1.55971),
    (52.636, 5.014, None),
    (60.098, 27.883, 1.55971),  # 20
    (-254.989, 1.0, None),
    (158.48, 18.301, 1.55971),
    (-1889.6, 19.412, None),
    (0.0, -4.449, None),
    (0.0, 11.198, None),  # 25
    (249.698, 11.5, 1.55971),
    (141.621, 95.251, None),
    (-146.113, 11.5, 1.55971),
    (-279.951, 14.507, None),
    (-195.876, -14.507, "mirror"),  # 30
    (-279.951, -11.5, 1.55971),
    (-146.113, -95.251, None),
    (141.621, -11.5, 1.55971),
    (249.698, -11.198, None),
    (198.917, 11.198, "mirror"),  # 35
    (249.698, 11.5, 1.55971),
    (141.621, 95.251, None),
    (-146.113, 11.5, 1.55971),
    (-279.951, 14.507, None),
    (0.0, 27.988, None),  # 40
    (-29.245, 26.188, 1.55971),
    (-38.617, 1.0, None),
    (-212.943, 16.904, 1.55971),
    (-108.498, 1.0, None),
    (-1195.7, 19.0, 1.55971),  # 45
    (-186.309, 1.0, None),
    (397.28, 24.0, 1.55971),
    (-447.1, 40.123, None),
    (184.325, 28.0, 1.55971),
    (-5827.0, 1.0, None),  # 50
    (94.479, 15.0, 1.55971),
    (73.235, 52.49, None),
    (-84.776, 10.0, 1.55971),
    (-134.685, 0.997, None),
    (548.32, 30.0, 1.55971),  # 55
    (-202.022, 1.37, None),
    (244.314, 24.0, 1.55971),
    (-390.876, 9.997, None),
    (-154.779, 26.099, 1.55971),
    (-221.429, 1.0, None),  # 60
    (170.308, 27.0, 1.55971),
    (5689.0, 1.0, None),
    (82.493, 29.706, 1.55971),
    (66.456, 1.0, None),
    (38.604, 31.198, 1.55971),  # 65
    (74.002, 16.468, None),  # 66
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
