"""Document scanner lens, 6 elements, 27.2 mm, f/4.5, 0.111 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 266.79  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-1.9931, 1.078e-05, -7.802e-05, -7.721e-06, -9.163e-06, 4.415e-06, 1.358e-06, -1.602e-07, -1.072e-07),
    8: (-0.0001, -0.000178, 6.476e-05, -6.989e-05, 1.777e-06, 2.469e-06, 7.882e-08, -8.793e-08, 1.215e-09),
    11: (-0.4144, -0.0003342, -5.789e-05, 2.968e-05, -6.139e-07, -1.517e-07, -4.322e-09, -7.68e-10, 8.917e-11),
    12: (-2.0, -0.0004122, 4.02e-05, 7.337e-06, 5.592e-07, -5.062e-08, -1.02e-08, -4.548e-10, 1.085e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.96, 1.19, 1.51742),  # 1
    (6.93, 1.17, None),
    (9.41, 4.27, 1.83481),
    (-223.15, 0.81, 1.74077),
    (9.38, 1.97, None),  # 5
    (0.0, 0.17, None),
    (23.53, 2.42, 1.53112),
    (292.93, 0.5, None),
    (-48.48, 5.6, 1.755),
    (-11.76, 7.39, None),  # 10
    (-10.13, 1.17, 1.58364),
    (-19.29, 15.90023, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
print(json.dumps(out))
