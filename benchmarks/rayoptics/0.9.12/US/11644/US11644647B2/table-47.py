"""Miniature camera lens, 7 elements, 4.592 mm, f/1.687. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9855, -0.0214, 0.0439, -0.0925, 0.0633, 0.0064, -0.0479, 0.0372, -0.0126, 0.0016),
    2: (-12.849, 0.0234, -0.0441, -0.1546, -0.0352, 0.7096, -1.0004, 0.6322, -0.1959, 0.0242),
    3: (-1.1002, -0.0276, 0.0854, -0.4269, 0.4011, 0.3152, -0.8128, 0.5995, -0.2021, 0.0266),
    4: (-7.367, -0.1684, 1.4677, -5.7804, 12.64, -16.742, 13.734, -6.8183, 1.8769, -0.22),
    5: (9.3187, -0.2245, 1.5162, -5.8569, 13.059, -17.823, 15.121, -7.7778, 2.2231, -0.2714),
    6: (1.6265, -0.0856, 0.2704, -0.9806, 2.415, -3.7649, 3.6777, -2.1905, 0.7327, -0.1058),
    7: (-4.7815, 0.0264, -0.5178, 1.9131, -4.2532, 5.8667, -5.0521, 2.6239, -0.7455, 0.0886),
    8: (5.8592, -0.0338, -0.0317, 0.0097, 0.0291, -0.0644, 0.0612, -0.0311, 0.0084, -0.0008),
    9: (-43.521, -0.002, -0.0021, 0.0436, -0.1236, 0.1389, -0.0871, 0.0311, -0.0059, 0.0005),
    10: (-12.729, -0.0608, 0.0286, 0.0052, -0.0244, 0.0182, -0.0074, 0.0018, -0.0002, 1e-05),
    11: (-16.199, 0.1227, -0.2762, 0.2845, -0.2154, 0.1043, -0.0311, 0.0056, -0.0006, 2e-05),
    12: (0.0242, -0.0902, 0.058, -0.0568, 0.029, -0.0088, 0.0017, -0.0002, 2e-05, -5e-07),
    13: (-0.8394, -0.4114, 0.2062, -0.0647, 0.0137, -0.0021, 0.0003, -2e-05, 2e-06, -5e-08),
    14: (-1.3743, -0.2983, 0.1734, -0.0777, 0.0258, -0.006, 0.0009, -9e-05, 5e-06, -1e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1378, 0.4606, 1.546),  # 1
    (2.721, 0.0424, None),
    (2.7717, 0.6, 1.546),
    (33.8379, 0.025, None),
    (5.9058, 0.23, 1.679),  # 5
    (2.958, 0.315, None),
    (6.7061, 0.5156, 1.546),
    (15.6197, 0.4883, None),
    (9.4476, 0.3912, 1.679),
    (5.2667, 0.1323, None),  # 10
    (2.49, 0.4534, 1.546),
    (2.6058, 0.1501, None),
    (1.429, 0.5074, 1.546),
    (1.2861, 0.4042, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.6767, None),  # 16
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
