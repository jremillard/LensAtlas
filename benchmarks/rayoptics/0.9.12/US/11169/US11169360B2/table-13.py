"""Miniature camera lens, 6 elements, 3.94 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0623, 0.00025438, -0.0050882, 0.032934, -0.11438, 0.2206, -0.26421, 0.1881, -0.074067, 0.01215),
    2: (-99.0, -0.061747, 0.13976, -0.14468, -0.06351, 0.39667, -0.56734, 0.41986, -0.16343, 0.026525),
    4: (-8.6662, -0.14932, 0.31146, -0.047608, -1.2257, 3.7017, -5.767, 5.2712, -2.6587, 0.57577),
    5: (-1.3088, -0.092734, 0.17439, 0.69707, -5.0302, 16.916, -34.161, 41.866, -28.65, 8.4449),
    6: (-50.9658, -0.067128, -0.15636, 1.4631, -8.4067, 27.987, -57.425, 71.003, -48.6, 14.165),
    7: (-90.3632, -0.12128, -0.01927, 0.28799, -1.6372, 4.1579, -6.6343, 6.5138, -3.5124, 0.79728),
    8: (-99.0, -0.20856, 0.19995, -0.64585, 1.7352, -3.0569, 2.8842, -1.1429, -0.0075519, 0.083034),
    9: (-99.0, -0.1909, 0.15493, -0.31236, 0.64139, -0.85804, 0.7067, -0.33768, 0.085265, -0.0087869),
    10: (-53.8026, -0.089117, 0.043839, -0.23339, 0.464, -0.51709, 0.35387, -0.15091, 0.036906, -0.0038923),
    11: (-6.1994, -0.086223, 0.14151, -0.30037, 0.35985, -0.24353, 0.098935, -0.024067, 0.0032357, -0.00018497),
    12: (-5.7646, -0.091542, -0.06174, 0.10165, -0.048259, 0.011941, -0.001685, 0.00013033, -4.4903e-06, 1.9733e-08),
    13: (-15.3496, -0.10687, 0.056157, -0.022433, 0.0057691, -0.00088541, 5.6429e-05, 2.8216e-06, -5.207e-07, 1.4461e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5603, 0.7663, 1.55),  # 1
    (8.588, 0.2028, None),
    (0.0, -0.1103, None),
    (4.4988, 0.19, 1.67),
    (2.4737, 0.2778, None),  # 5
    (9.272, 0.4261, 1.54),
    (30.9846, 0.1584, None),
    (-12.1868, 0.4104, 1.67),
    (-116.3438, 0.239, None),
    (21.082, 0.6838, 1.55),  # 10
    (-1.2475, 0.2442, None),
    (-2.0439, 0.295, 1.54),
    (1.8604, 0.2129, None),
    (0.0, 0.135, 1.52),
    (0.0, 0.5836, None),  # 15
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
