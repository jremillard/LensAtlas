"""Miniature camera lens, 6 elements, 4.304 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.15599, 0.014304, -0.0083779, -0.0016523, 0.016838, -0.0038166, 0.0055299, -0.0043663),
    2: (15.055, -0.15383, 0.11856, -0.017541, -0.022992, 0.01411, 0.0056727, -0.011244),
    3: (23.086, -0.15439, 0.16208, -0.06024, -0.020726, 0.011037, 0.008479, -0.010309),
    4: (5.2555, -0.053869, 0.087618, -0.029727, 0.0090919, -0.040186, 0.041101, -0.012159),
    5: (0.0, -0.04947, -0.0074381, -0.0073736, -0.014993, 0.022671, -0.030083, 0.013953),
    6: (-1.6148, -0.065351, -0.018262, 0.00015346, 0.002949, -0.012771, 0.0091556, -0.0028854),
    7: (-40.986, -0.12715, 0.073573, -0.012962, -0.00028512, 0.0023227, -0.0013146, 0.00018299),
    8: (-32.607, -0.11925, 0.059953, -0.001076, -0.0020323, -0.00028984, 0.0001144, -5.4492e-06),
    9: (-2.4529, -0.06443, 0.00037391, -0.00032788, -0.0010771, 0.00056556, -0.00018363, 1.3998e-05),
    10: (-1733.9, 0.037187, -0.031616, 0.0089492, -0.0015686, 0.00017716, -1.5493e-05, 9.6535e-07),
    11: (-1.6392, 0.022581, -0.015565, 0.0058345, -0.00098789, 8.9973e-05, -4.2219e-06, 6.8859e-08),
    12: (-295.1, 0.0044601, -0.0083337, 0.0026736, -0.00050965, 5.2744e-05, -2.6725e-06, 5.6497e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.757, 0.475, 1.5439),  # 1
    (4.954, 0.077, None),
    (5.896, 0.319, 1.902),
    (3.36, 0.389, None),
    (36.46, 0.532, 1.713),  # 5
    (-4.608, 0.33, None),
    (-4.442, 0.36, 1.6355),
    (-10.767, 0.354, None),
    (2.884, 0.553, 1.5352),
    (-46.08, 0.83, None),  # 10
    (-1.384, 0.199, 1.5352),
    (-24.954, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.222, None),  # 14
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
out["f"] = focal_length(lens)
print(json.dumps(out))
