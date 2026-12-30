"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.057  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.011535, 0.000262, -0.000324, 2.5e-05, 0.0),
    4: (0.0, 0.003551, 0.016353, -0.015941, 0.014954, -0.004295),
    5: (0.0, -0.024366, 0.010204, -0.004246, 0.00024, 0.0),
    6: (0.0, -0.000494, -0.000707, 0.0, 0.0, 0.0),
    8: (0.0, 0.030207, -0.016653, 0.005933, -0.002546, 0.0),
    9: (0.0, 0.097523, -0.051311, 0.016708, 0.000351, 0.0),
    10: (0.0, 0.059749, -0.038996, 0.011255, 0.001721, 0.0),
    11: (0.0, 0.023319, 0.004766, -0.000966, -0.000139, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.791, 0.796, 1.7725),  # 1
    (2.843, 1.579, None),
    (-36.789, 0.442, 1.5348),
    (1.683, 1.153, None),
    (-14.346, 1.549, 1.6612),  # 5
    (-2.985, 0.868, None),
    (0.0, 0.611, None),
    (4.157, 1.046, 1.5348),
    (-1.556, 0.1, None),
    (-1.73, 0.4, 1.6612),  # 10
    (27.47, 0.1, None),
    (7.917, 1.697, 1.755),
    (-3.258, 0.1, None),
    (0.0, 0.4, 1.5168),
    (0.0, 2.107, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
