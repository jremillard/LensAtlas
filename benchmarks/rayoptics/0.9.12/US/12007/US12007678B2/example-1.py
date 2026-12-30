"""Projection lens with an image inside, 25 elements, -11.1 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.55  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-111.4649, 0.0001366163, -6.428096e-07, -1.557642e-08, 1.019733e-10, 2.650002e-12, -1.815933e-14, -7.229382e-17, 1.84752e-19, 4.831431e-22, -5.668487e-23, 1.143693e-24, 1.397605e-26, -1.429345e-28, 6.830258e-31, -1.116066e-32, 8.680185e-35, 0.0, 0.0),
    2: (1.9322, 0.0001860209, -5.407498e-07, -2.182229e-08, -1.781996e-10, 7.055865e-13, 9.968883e-15, 9.849165e-16, -3.622591e-18, 1.020132e-19, -2.945852e-21, -3.428635e-23, 1.666661e-25, 1.03616e-26, -5.880049e-29, -1.182233e-31, -1.714698e-34, 0.0, 0.0),
    25: (0.0, 0.0, 2.464206e-06, 0.0, -2.336798e-09, 0.0, -5.632634e-13, 0.0, 1.120895e-15, 0.0, -1.57084e-18, 0.0, 1.095355e-21, 0.0, -1.722241e-25, 0.0, -4.289037e-29, 0.0, 3.941891e-33),
    26: (0.0, 0.0, 4.471324e-06, 0.0, -2.779875e-09, 0.0, -2.517168e-13, 0.0, 1.227886e-16, 0.0, 7.31447e-21, 0.0, 1.230487e-22, 0.0, 2.405275e-26, 0.0, -4.068513e-29, 0.0, 6.032799e-33),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-150.419, 7.5, 1.50919),  # 1
    (153.318, 15.74, None),
    (108.006, 3.94, 1.83481),
    (42.953, 19.96, None),
    (170.621, 3.26, 1.83481),  # 5
    (39.995, 21.81, None),
    (-68.348, 2.86, 1.497),
    (127.868, 32.05, None),
    (343.939, 10.41, 1.883),
    (-115.543, 0.1, None),  # 10
    (140.12, 9.13, 1.883),
    (1471.152, 67.17, None),
    (102.439, 9.73, 1.618),
    (-64.102, 7.61, None),
    (-46.476, 2.05, 1.738),  # 15
    (160.859, 3.82, None),
    (-122.314, 2.02, 1.86966),
    (168.799, 2.94, None),
    (345.451, 14.93, 1.497),
    (-49.673, 4.62, None),  # 20
    (326.911, 12.92, 1.437),
    (-70.798, 1.69, None),
    (-187.747, 6.32, 1.437),
    (-98.076, 1.16, None),
    (3527.093, 8.19, 1.58699),  # 25
    (-119.394, 164.71, None),
    (0.0, 12.45, 1.83481),
    (-135.95, 36.16, None),
    (-174.66, 4.39, 1.738),
    (147.713, 9.21, None),  # 30
    (-458.416, 11.04, 1.83481),
    (-93.557, 58.22, None),
    (-114.611, 8.96, 1.437),
    (-76.366, 113.25, None),
    (0.0, 28.0, None),  # 35
    (-2454.824, 3.42, 1.48749),
    (-222.448, 11.51, None),
    (128.44, 11.28, 1.437),
    (-79.575, 4.72, None),
    (-71.701, 2.0, 1.738),  # 40
    (860.0, 6.02, None),
    (57.277, 12.18, 1.437),
    (-372.69, 0.45, None),
    (-285.811, 4.71, 1.738),
    (69.14, 11.4, None),  # 45
    (513.693, 7.86, 1.437),
    (-145.3, 10.8, None),
    (206.867, 4.02, 1.86966),
    (1107.683, 15.44, None),
    (-518.953, 6.68, 1.86966),  # 50
    (-115.57, 15.0, None),
    (0.0, 70.0, 1.5168),
    (0.0, 32.65, None),  # 53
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
