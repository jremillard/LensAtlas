"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.63  # nm
STOP = 30
EPD = 1.0  # no value depends on it
DISTANCE = 26.737  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, -6.26e-09, 2.06e-12, -6.06e-17, 9.79e-21, -1.35e-24, 9e-29, 0.0, 0.0),
    14: (0.0, 1.72e-08, 3.66e-13, 8.9e-18, 1.17e-22, 7.83e-27, 0.0, 0.0, 0.0),
    26: (0.0, -5.67e-11, -3.02e-14, -6.77e-19, -1.74e-22, 1.78e-26, -1.75e-30, 8.35e-35, -2.03e-39),
    31: (0.0, 1.96e-08, 1.34e-12, -1.76e-16, 1.43e-19, -5.09e-23, 1.14e-26, -1.39e-30, 7.66e-35),
    38: (0.0, -5.6e-08, -6.6e-12, 1.87e-15, -5.3e-19, 1.03e-22, -7.02e-27, 0.0, 0.0),
    41: (0.0, -5.82e-09, 1.33e-11, 4.77e-15, 9.39e-18, -3.77e-21, 1.63e-24, 0.0, 0.0),
    44: (0.0, -3.2e-07, 3.78e-10, 6.07e-13, -1.98e-15, 6.11e-18, -7.14e-21, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-366.9645, 15.0, 1.55841),  # 1
    (415.6221, 0.708, None),
    (256.8403, 15.0, 1.55841),
    (600.266, 22.819, None),
    (-168.4344, 15.0, 1.55841),  # 5
    (1523.0512, 16.298, None),
    (-320.6541, 23.151, 1.55841),
    (-177.2161, 0.7, None),
    (696.7469, 28.536, 1.55841),
    (-556.3056, 0.7, None),  # 10
    (305.0769, 48.354, 1.55841),
    (2871.7213, 109.377, None),
    (0.0, -109.377, "mirror"),
    (-199.288, -27.759, 1.55841),
    (-448.2896, -0.789, None),  # 15
    (-144.8182, -51.573, 1.55841),
    (-814.4178, -5.106, None),
    (-336.8842, -16.074, 1.55841),
    (-118.996, -23.692, None),
    (-356.8073, -15.0, 1.55841),  # 20
    (-114.0033, -43.916, None),
    (139.4303, -15.0, 1.55841),
    (-603.1581, -7.132, None),
    (0.0, -194.813, 1.55841),
    (0.0, -20.251, None),  # 25
    (382.9129, 20.251, "mirror"),
    (0.0, 109.907, 1.55841),
    (0.0, -109.907, "mirror"),
    (0.0, -2.5, None),
    (0.0, -2.5, None),  # 30
    (-243.6014, -15.0, 1.55841),
    (-167.8596, -0.7, None),
    (-100.3661, -31.95, 1.55841),
    (-593.7295, -13.613, None),
    (366.2235, -31.682, 1.55841),  # 35
    (-1205.5606, -0.7, None),
    (-474.0574, -15.0, 1.55841),
    (287.5815, -0.7, None),
    (-96.5382, -15.0, 1.55841),
    (-218.7472, -0.7, None),  # 40
    (-77.7014, -30.491, 1.55841),
    (-204.5141, -0.7, None),
    (-202.1856, -21.49, 1.55841),
    (-39102.8993, -4.022, None),  # 44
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
