"""Projection lens for a television tube, 135.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2873.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.939e-07, -5.5931e-12, 5.0354e-16, 3.2444e-19),
    3: (0.0, -5.4609e-07, -3.6923e-12, -3.9201e-14, 2.8825e-18),
    7: (0.0, -1.586e-07, -9.5835e-11, 2.291e-14, -3.485e-18),
    13: (0.0, 4.9521e-07, -3.1526e-10, 2.2888e-13, -6.4687e-17),
    14: (0.0, -3.3219e-07, -1.6638e-11, 1.4466e-13, 3.6326e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (114.445, 23.93, 1.49037),  # 1
    (429.377, 1.0, None),
    (74.862, 6.0, 1.49037),
    (71.846, 31.32, None),
    (-445.934, 4.0, 1.58557),  # 5
    (84.458, 31.54, 1.49037),
    (4413.017, 1.0, None),
    (100.64, 29.67, 1.58913),
    (-309.463, 1.0, None),
    (227.188, 9.08, 1.58913),  # 10
    (705.373, 13.17, None),
    (437.044, 10.0, 1.48928),
    (1398.595, 37.18, None),
    (-50.915, 5.0, 1.48874),
    (-65.0, 15.0, 1.4366),  # 15
    (0.0, 14.1, 1.55206),  # 16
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
