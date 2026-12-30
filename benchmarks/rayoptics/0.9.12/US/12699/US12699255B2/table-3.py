"""Wide-angle lens, 6 elements, 2.88 mm, f/1.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4  # not given in the patent
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    1: (0.0, -0.0068, 0.002866, 7.73e-05, 7.123e-06, 6.031e-07, 2.634e-08),
    2: (0.0, 0.001055, -0.001805, -2.578e-05, 2.924e-05, 1.28e-06, -5.736e-07),
    3: (-12.648, -0.003775, -0.005179, -0.001526, -0.0003977, -3.727e-05, 2.297e-05),
    5: (-1.584, -0.002705, -0.001024, -0.000138, 4.881e-06, 1.706e-05, 1.073e-05),
    6: (0.0, 6.71e-06, -5.063e-05, 8.607e-06, 1.04e-05, 2.369e-06, -1.259e-06),
    7: (0.0, -0.007865, -0.004201, -0.0005913, -6.098e-05, -7.227e-06, -2.02e-06),
    8: (0.0, 1.689e-05, -0.0001348, 0.0001128, 1.191e-06, -1.15e-05, 2.256e-06),
    9: (0.0, -2.033e-05, 0.0003278, -7.891e-05, -2.396e-05, -4.442e-07, 1.758e-06),
    10: (0.661, -0.16, -0.037, 0.007012, 4.418e-05, -0.0001821, 3.993e-06),
    11: (0.0001, 9.563e-05, 5.88e-05, 5.524e-05, 4.167e-06, -4.528e-09, -1.678e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.488, 0.22, 1.59),  # 1
    (4.433, 1.527, None),
    (5.01, 2.09, 1.53),
    (0.0, 2.1, 1.53),
    (-3.76, 0.042, None),  # 5
    (6.892, 1.0, 1.53),
    (-15.705, 0.024, None),
    (8.549, 1.047, 1.53),
    (-7.953, 1.241, None),
    (-3.915, 0.16, 1.59),  # 10
    (-80.0, 0.339, None),  # 11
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
                coefs=[*terms],  # starts with r^2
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
