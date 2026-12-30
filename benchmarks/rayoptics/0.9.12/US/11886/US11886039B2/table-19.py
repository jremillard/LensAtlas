"""Miniature camera lens, 6 elements, 3.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3739, -0.02913, 0.096542, -1.1118, 6.0109, -20.259, 41.75, -51.834, 35.327, -10.184),
    2: (-1.3051, -0.19241, 0.12968, 1.1037, -8.2666, 33.701, -85.005, 128.39, -105.37, 35.935),
    3: (0.0, -0.22848, 0.29311, 2.2059, -16.393, 65.356, -160.62, 238.64, -194.01, 65.919),
    4: (-4.2507, -0.05534, 0.42815, -1.5633, 13.878, -76.665, 242.51, -438.39, 422.74, -166.45),
    5: (98.9588, -0.19162, 1.3608, -13.027, 74.894, -284.42, 689.72, -1026.7, 846.79, -290.41),
    6: (0.0, -0.43846, 2.2791, -12.194, 46.96, -129.96, 242.76, -291.25, 202.73, -61.188),
    7: (0.0, -0.66648, 1.6478, -4.0877, 5.8052, 1.6142, -23.598, 41.3, -30.863, 8.6058),
    8: (0.0, -0.47999, 0.93909, -2.4747, 5.8106, -9.8802, 11.381, -8.0606, 3.0968, -0.49079),
    9: (4.5951, -0.124, 0.10388, -0.18483, 0.26777, -0.3794, 0.30142, -0.12301, 0.024829, -0.00198),
    10: (-25.4005, -0.04388, -0.0601, 0.37389, -0.5491, 0.38065, -0.14507, 0.031156, -0.00352, 0.000162),
    11: (-8.2599, -0.58616, 0.77203, -0.52175, 0.21781, -0.05886, 0.010317, -0.00113, 7.04e-05, -1.9e-06),
    12: (-2.8017, -0.31262, 0.31632, -0.19541, 0.075563, -0.01829, 0.002636, -0.0002, 5.61e-06, 6.36e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2598, 0.5112, 1.55),  # 1
    (4.4347, 0.0566, None),
    (7.1376, 0.21, 1.68),
    (3.0783, 0.2179, None),
    (19.9649, 0.2242, 1.55),  # 5
    (15.7414, 0.1037, None),
    (5.6979, 0.2302, 1.68),
    (6.9731, 0.5147, None),
    (4.2298, 0.4723, 1.55),
    (-4.2407, 0.5651, None),  # 10
    (-1.6473, 0.315, 1.55),
    (5.5678, 0.3183, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.1508, None),  # 14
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
