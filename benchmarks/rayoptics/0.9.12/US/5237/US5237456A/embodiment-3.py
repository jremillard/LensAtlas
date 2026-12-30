"""Projection lens for a television tube, 134.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2877.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9635e-07, -1.2315e-11, 3.2163e-15, -6.2724e-21),
    3: (0.0, -5.3202e-07, -1.0469e-11, -3.7458e-14, 3.694e-18),
    7: (0.0, -7.2188e-08, -5.4865e-11, 7.5315e-15, -2.1447e-19),
    11: (0.0, 2.5169e-07, -3.1203e-10, 2.1362e-13, -5.5256e-17),
    12: (0.0, -1.041e-06, 7.3614e-10, -2.6902e-13, 8.3176e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (112.386, 25.74, 1.49037),  # 1
    (338.825, 1.0, None),
    (76.436, 6.0, 1.49037),
    (77.164, 26.59, None),
    (-2557.699, 4.0, 1.58557),  # 5
    (69.258, 31.63, 1.49037),
    (464.659, 1.0, None),
    (99.844, 34.55, 1.58913),
    (-184.492, 19.63, None),
    (255.391, 10.0, 1.48928),  # 10
    (1010.03, 37.58, None),
    (-49.762, 5.0, 1.48874),
    (-60.0, 15.0, 1.4366),
    (0.0, 10.3, 1.55206),  # 14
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
out["bf"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
