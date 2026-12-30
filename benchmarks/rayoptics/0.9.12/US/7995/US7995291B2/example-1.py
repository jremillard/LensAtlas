"""Document scanner lens, 6 elements, 31.4 mm, f/4.5, 0.22 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 173.76  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-0.0031, 8.346e-06, 9.859e-06, 2.831e-05, -8.065e-06, -6.517e-07, 4.165e-07, 1.014e-07, -2.96e-08),
    8: (0.0, -9.93e-05, 0.0001711, -2.352e-05, 6.034e-07, 4.713e-07, 2.772e-08, -9.005e-09, -3.832e-10),
    11: (0.0, -0.0009658, -2.778e-05, 3.558e-06, -3.003e-07, 1.003e-09, 1.526e-09, 1.509e-10, -1.137e-11),
    12: (0.0, -0.0009484, 1.027e-06, 9.595e-07, 9.006e-08, 4.936e-10, -1.723e-10, -9.511e-12, 4.33e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.98, 1.34, 1.59551),  # 1
    (10.16, 1.73, None),
    (14.17, 4.9, 1.83481),
    (369.49, 0.99, 1.84666),
    (22.54, 3.09, None),  # 5
    (0.0, 0.01, None),
    (22.47, 2.27, 1.53112),
    (48.26, 0.64, None),
    (-91.65, 10.9, 1.755),
    (-16.3, 11.58, None),  # 10
    (-14.05, 2.46, 1.58364),
    (-85.64, 15.88177, None),  # 12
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
