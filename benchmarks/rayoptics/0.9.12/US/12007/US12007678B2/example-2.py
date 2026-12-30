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
    1: (-120.6838, 0.00013709, -6.395981e-07, -1.554154e-08, 1.017167e-10, 2.651309e-12, -1.811654e-14, -7.159675e-17, 1.817588e-19, 5.459378e-22, -5.603592e-23, 1.160333e-24, 1.413026e-26, -1.409958e-28, 6.94063e-31, -1.112583e-32, 8.652139e-35, 0.0, 0.0),
    2: (1.9306, 0.0001860304, -5.394286e-07, -2.181641e-08, -1.783394e-10, 7.049241e-13, 9.953124e-15, 9.846407e-16, -3.622593e-18, 1.018807e-19, -2.947412e-21, -3.429782e-23, 1.665889e-25, 1.036376e-26, -5.873154e-29, -1.202604e-31, -1.454433e-34, 0.0, 0.0),
    25: (0.0, 0.0, 2.415001e-06, 0.0, -2.351079e-09, 0.0, -5.621732e-13, 0.0, 1.123939e-15, 0.0, -1.56919e-18, 0.0, 1.096247e-21, 0.0, -1.714836e-25, 0.0, -4.201806e-29, 0.0, 5.103806e-33),
    26: (0.0, 0.0, 4.510063e-06, 0.0, -2.766601e-09, 0.0, -2.494474e-13, 0.0, 1.231342e-16, 0.0, 8.168097e-21, 0.0, 1.2427e-22, 0.0, 2.505676e-26, 0.0, -3.980853e-29, 0.0, 6.551791e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-153.996, 7.51, 1.50919),  # 1
    (153.44, 15.78, None),
    (107.793, 3.88, 1.83481),
    (42.998, 19.54, None),
    (167.979, 3.22, 1.83481),  # 5
    (40.048, 21.41, None),
    (-68.393, 2.82, 1.497),
    (127.486, 31.9, None),
    (346.058, 10.06, 1.883),
    (-116.085, 0.1, None),  # 10
    (137.988, 8.99, 1.883),
    (1464.12, 67.15, None),
    (102.238, 9.59, 1.618),
    (-64.371, 7.63, None),
    (-46.726, 2.04, 1.738),  # 15
    (163.998, 3.88, None),
    (-123.716, 2.8, 1.86966),
    (170.976, 2.89, None),
    (332.539, 14.72, 1.497),
    (-49.826, 3.22, None),  # 20
    (319.315, 13.01, 1.437),
    (-70.425, 0.68, None),
    (-191.676, 5.04, 1.437),
    (-98.381, 1.48, None),
    (8568.373, 7.65, 1.58699),  # 25
    (-122.534, 162.17, None),
    (430.821, 14.25, 1.83481),
    (-164.971, 33.65, None),
    (-165.73, 31.65, 1.738),
    (143.231, 9.42, None),  # 30
    (-430.942, 10.34, 1.83481),
    (-94.983, 64.48, None),
    (-111.766, 7.61, 1.437),
    (-76.456, 109.98, None),
    (0.0, 22.37, None),  # 35
    (1322.721, 3.23, 1.48749),
    (-299.687, 15.17, None),
    (142.225, 14.64, 1.437),
    (-79.014, 3.63, None),
    (-72.956, 2.0, 1.738),  # 40
    (638.307, 9.06, None),
    (56.755, 11.15, 1.437),
    (-393.855, 0.57, None),
    (-278.905, 2.0, 1.738),
    (69.544, 11.7, None),  # 45
    (499.711, 7.65, 1.437),
    (-136.644, 8.98, None),
    (208.064, 4.0, 1.86966),
    (963.214, 20.52, None),
    (-493.726, 6.78, 1.86966),  # 50
    (-115.091, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 38.86, None),  # 53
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
