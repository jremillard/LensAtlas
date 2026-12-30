"""Projection lens, 19 elements, 8.751 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 3.0647e-05, -5.6495e-08, 1.4268e-10, -2.5261e-13, 2.1153e-16, -2.8793e-20, -7.8945e-23),
    4: (-0.6019, -6.3577e-05, 3.0741e-07, -1.3791e-09, 4.8096e-12, -2.4438e-14, 6.5846e-17, -6.8633e-20),
    19: (0.0, 6.639e-05, -1.6847e-07, -8.0455e-10, -5.2939e-12, 9.4671e-14, -3.9802e-16, 5.8023e-19),
    20: (0.0, 8.4774e-05, -5.1733e-07, 1.5365e-09, -1.1629e-11, 8.7673e-14, -3.0403e-16, 3.9255e-19),
    34: (0.0, -1.8655e-05, -4.8786e-08, 2.3689e-10, -6.7464e-13, 1.6178e-15, 1.9887e-18, -7.2994e-21),
    35: (0.0, -4.2054e-06, -2.9125e-08, 7.6152e-11, 4.32e-13, -2.9895e-15, 9.9719e-18, -1.067e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (76.951, 3.5, 1.812),  # 1
    (33.995, 5.2, None),
    (79.064, 4.0, 1.585),
    (12.738, 26.49, None),
    (103.803, 2.5, 1.854),  # 5
    (16.864, 7.8, 1.595),
    (-15.524, 0.57, None),
    (-12.983, 1.2, 1.854),
    (40.272, 7.2, 1.595),
    (-19.236, 0.5, None),  # 10
    (79.18, 9.3, 1.44),
    (-24.638, 18.25, None),
    (60.437, 5.75, 1.816),
    (-656.264, 0.5, None),
    (25.611, 6.5, 1.812),  # 15
    (45.98, 19.9, None),
    (-38.862, 1.5, 1.518),
    (34.255, 10.55, None),
    (288.093, 3.5, 1.533),
    (41.39, 7.9, None),  # 20
    (-131.475, 7.9, 1.854),
    (-26.862, 0.5, None),
    (20.778, 7.1, 1.776),
    (50.363, 13.64, None),
    (0.0, 4.95, None),  # 25
    (-15.246, 1.3, 1.812),
    (0.0, 4.2, 1.591),
    (-20.0, 3.79, None),
    (-17.277, 1.2, 1.725),
    (30.708, 8.0, 1.518),  # 30
    (-25.435, 0.5, None),
    (51.638, 10.5, 1.595),
    (-34.36, 0.8, None),
    (-100.132, 6.2, 1.585),
    (-31.433, 3.0, None),  # 35
    (0.0, 32.87, 1.518),
    (0.0, 2.0, None),
    (0.0, 17.7, 1.812),
    (0.0, 5.2, None),  # 39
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
