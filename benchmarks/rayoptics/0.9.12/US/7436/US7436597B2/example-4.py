"""Projection lens, 13 elements, focal length 1, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, -0.008794, 0.01401, -0.001999, -0.0003814, 0.0001304, -7.213e-06, -1.156e-06, 1.075e-07, 8.136e-09, -1.083e-09, -6.686e-12, 2.059e-12, 4.14e-13, 3.868e-14, -1.935e-15, -1.17e-15, -1.837e-16, 2.609e-17),
    2: (-3.798, -0.0103, 0.01416, -0.002407, -2.536e-05, 1.598e-05, -1.233e-06, 1.654e-06, -1.035e-07, -5.533e-08, 6.147e-09, 1.148e-11, 2.518e-12, 6.104e-15, -1.374e-13, -1.934e-14, -9.989e-16, 5.613e-16, -2.892e-17),
    15: (0.0, 0.0, 0.01682, 0.0, -0.0009533, 0.0, 3.533e-05, 0.0, 6.355e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 0.0, 0.01604, 0.0, -0.000703, 0.0, -4.415e-07, 0.0, 8.291e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.279, 1.172, 1.491),  # 1
    (-13.253, 0.688, None),
    (12.75, 0.42, 1.84666),
    (5.17, 3.635, None),
    (-26.935, 0.261, 1.713),  # 5
    (3.025, 2.93, 1.6398),
    (-3.78, 1.339, 1.804),
    (11.568, 12.934, None),
    (0.0, 2.849, None),
    (4.674, 0.81, 1.84666),  # 10
    (16.877, 1.261, None),
    (-22.725, 0.209, 1.804),
    (3.042, 1.587, 1.497),
    (-6.397, 0.05, None),
    (-5.014, 0.42, 1.491),  # 15
    (-9.59, 0.05, None),
    (7.406, 1.527, 1.48749),
    (-3.069, 0.221, 1.834),
    (5.567, 1.381, 1.497),
    (-6.976, 0.067, None),  # 20
    (13.289, 1.602, 1.497),
    (-4.545, 3.853, None),
    (0.0, 6.387, 1.51633),
    (0.0, -0.003730728, None),  # 24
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
