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
    1: (-119.4491, 0.0001365299, -6.436096e-07, -1.560324e-08, 1.021146e-10, 2.651793e-12, -1.812828e-14, -7.202431e-17, 1.944362e-19, 5.001509e-22, -5.60595e-23, 1.156948e-24, 1.395159e-26, -1.442562e-28, 6.680577e-31, -1.137045e-32, 8.295887e-35, 0.0, 0.0),
    2: (1.9425, 0.0001864329, -5.398429e-07, -2.185322e-08, -1.787108e-10, 6.940895e-13, 9.757488e-15, 9.814859e-16, -3.657555e-18, 1.015151e-19, -2.953251e-21, -3.435002e-23, 1.661758e-25, 1.037122e-26, -5.860167e-29, -1.102597e-31, 1.417173e-35, 0.0, 0.0),
    25: (0.0, 0.0, 2.421442e-06, 0.0, -2.340972e-09, 0.0, -5.625175e-13, 0.0, 1.121958e-15, 0.0, -1.570027e-18, 0.0, 1.095857e-21, 0.0, -1.714197e-25, 0.0, -4.18093e-29, 0.0, 5.30374e-33),
    26: (0.0, 0.0, 4.516746e-06, 0.0, -2.774087e-09, 0.0, -2.528468e-13, 0.0, 1.235647e-16, 0.0, 8.390623e-21, 0.0, 1.243009e-22, 0.0, 2.51207e-26, 0.0, -3.980066e-29, 0.0, 6.553663e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-152.115, 7.53, 1.50919),  # 1
    (153.36, 15.7, None),
    (108.435, 3.87, 1.83481),
    (42.849, 19.53, None),
    (172.104, 3.22, 1.83481),  # 5
    (40.005, 21.62, None),
    (-68.348, 2.83, 1.497),
    (124.144, 32.0, None),
    (332.406, 10.39, 1.883),
    (-116.928, 0.97, None),  # 10
    (138.163, 9.99, 1.883),
    (1450.712, 67.17, None),
    (97.555, 9.58, 1.618),
    (-66.291, 7.68, None),
    (-47.461, 2.02, 1.738),  # 15
    (155.249, 5.11, None),
    (-121.645, 2.97, 1.86966),
    (170.284, 2.75, None),
    (319.724, 14.33, 1.497),
    (-49.9, 3.05, None),  # 20
    (309.581, 12.72, 1.437),
    (-71.125, 1.11, None),
    (-180.458, 4.88, 1.437),
    (-95.386, 0.53, None),
    (6071.656, 7.73, 1.58699),  # 25
    (-123.491, 164.97, None),
    (0.0, 13.42, 1.83481),
    (-136.491, 40.23, None),
    (-177.886, 20.4, 1.738),
    (146.429, 9.22, None),  # 30
    (-485.77, 10.97, 1.83481),
    (-94.134, 62.51, None),
    (-114.287, 9.71, 1.437),
    (-76.106, 114.06, None),
    (0.0, 23.62, None),  # 35
    (-2635.832, 3.94, 1.48749),
    (-223.849, 5.5, None),
    (160.049, 9.37, 1.437),
    (-77.491, 3.6, None),
    (-71.168, 2.0, 1.738),  # 40
    (468.419, 11.22, None),
    (56.343, 11.11, 1.437),
    (-372.164, 0.54, None),
    (-270.785, 2.88, 1.738),
    (68.948, 10.99, None),  # 45
    (396.788, 6.96, 1.437),
    (-134.491, 7.69, None),
    (203.79, 4.27, 1.86966),
    (906.718, 23.91, None),
    (-471.539, 7.63, 1.86966),  # 50
    (-113.447, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 45.0, None),  # 53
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
