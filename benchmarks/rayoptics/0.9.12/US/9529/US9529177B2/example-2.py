"""Miniature camera lens, 5 elements, 3.89 mm, f/2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    2: (-0.05833702, 0.067728011, -1.1924064, 3.3538051, 3.1252559, -44.461249, 119.32749, -156.39909, 103.97295, -28.152748),
    3: (-9.9683351, -0.14262294, 0.15859261, -2.6486639, 13.09513, -34.791929, 54.145477, -49.731362, 25.199275, -5.5080569),
    4: (11.491128, -0.073353333, 1.5273929, -2.6829713, -5.678912, 33.811153, -67.920503, 72.086228, -39.926134, 9.0584398),
    5: (-11.000009, 0.17629306, 0.45833825, -1.8713456, 5.3387048, -12.492119, 20.599903, -21.639648, 12.983465, -3.3490428),
    6: (-1.60216677, -0.23146859, 2.0546312, -8.414057, 25.504013, -53.220552, 73.436554, -62.874972, 29.938998, -6.0333231),
    7: (-4.6129815, -1.0722291, 2.2559092, -2.0209435, 1.4665871, -4.2523862, 10.190754, -11.481348, 6.1400542, -1.2799898),
    8: (9.0, -0.097215398, 2.079417, -9.7204062, 22.180122, -29.946842, 25.15535, -12.919475, 3.7012619, -0.45135214),
    9: (-2.4956909, -0.33467284, 0.30684809, -0.14952634, 0.23593894, -0.3306581, 0.22115426, -0.067496931, 0.0026327363, 0.0023401424),
    10: (-2.949862, 0.094319987, -0.28588467, 0.7707408, -1.5423801, 1.8692291, -1.3752078, 0.61009383, -0.15076183, 0.015957035),
    11: (1.9375442, 0.013476585, -0.010217624, 0.050978785, -0.25906706, 0.38554666, -0.28375561, 0.11478965, -0.024436764, 0.0021344309),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (2.2066, 0.6481, 1.54488),
    (-2.9267, 0.0996, None),
    (-3.9204, 0.258, 1.63351),
    (400.3962, 0.6326, None),  # 5
    (-0.9879, 0.4158, 1.54488),
    (-0.7465, 0.1145, None),
    (-400.3603, 0.5227, 1.63351),
    (4.3891, 0.3398, None),
    (-3.6264, 0.55, 1.54488),  # 10
    (7.4036, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.4227, None),  # 13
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
