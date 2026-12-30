"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 537.071  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -9.80896e-11, -3.74676e-16, -8.30862e-22, -7.05084e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13337.695, 38.029, 1.508385),  # 1
    (-559.442, 0.1, None),
    (329.313, 71.406, 1.508385),
    (4423.247, 0.1, None),
    (208.809, 57.0, 1.508385),  # 5
    (247.488, 54.831, None),
    (889.869, 50.0, 1.508385),
    (140.636, 362.13, None),
    (-277.199, 15.0, 1.508385),
    (-485.421, 540.415, None),  # 10
    (-1017.359, -540.415, "mirror"),
    (-485.421, -15.0, 1.508385),
    (-277.199, -326.174, None),
    (-494.427, -48.25, 1.508385),
    (491.077, -38.033, None),  # 15
    (361.893, -10.0, 1.508385),
    (-260.009, -40.978, None),
    (-279.421, -17.86, 1.508385),
    (-543.231, -934.426, None),
    (1153.584, 773.262, "mirror"),  # 20
    (187.601, 29.381, 1.467877),
    (-1450.353, 6.033, None),
    (-391.392, 9.0, 1.508385),
    (179.475, 3.183, None),
    (213.669, 29.199, 1.467877),  # 25
    (-621.952, 0.1, None),
    (137.369, 29.803, 1.508385),
    (458.595, 0.1, None),
    (135.18, 28.421, 1.467877),
    (268.007, 0.1, None),  # 30
    (121.989, 16.84, 1.508385),
    (87.217, 11.99, None),
    (111.525, 42.765, 1.467877),
    (841.067, 19.747, None),  # 34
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
