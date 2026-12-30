"""Document scanner lens, 6 elements, 31 mm, f/4.5, 0.22 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 171.24  # of the object

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (-2.0, -0.0001153, 1.933e-05, -7.928e-06, 4.234e-07, 6.59e-08, 4.748e-09, -5.739e-10, -1.235e-11),
    10: (-2.0, -0.0002636, 2.886e-06, -2.47e-06, -6.847e-07, 3.602e-09, 8.835e-09, 1.134e-09, -1.151e-10),
    11: (-0.0022, -0.001365, -0.000108, 1.966e-05, -2.589e-06, 1.949e-09, 1.202e-08, 6.484e-10, -7.41e-11),
    12: (-2.0, -0.001298, -5.434e-05, 3.257e-06, 1.566e-07, -1.558e-09, -3.149e-10, -9.408e-12, 6.107e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.48, 1.46, 1.7552),  # 1
    (11.61, 2.08, None),
    (17.34, 6.27, 1.83481),
    (-121.71, 1.09, 1.6668),
    (31.3, 3.44, None),  # 5
    (0.0, 2.85, None),
    (50.69, 7.49, 1.618),
    (-26.64, 1.6, None),
    (-27.78, 4.58, 1.53112),
    (-13.76, 7.89, None),  # 10
    (-20.0, 3.55, 1.58364),
    (38.89, 15.8507, None),  # 12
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
