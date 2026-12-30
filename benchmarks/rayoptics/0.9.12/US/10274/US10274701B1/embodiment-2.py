"""Miniature camera lens, 7 elements, 3.831 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.96827, -0.014309111, 0.059824926, -0.16401195, 0.26168536, -0.22199283, 0.095015965, -0.013946212),
    2: (26.812, -0.10933309, 0.25593438, -0.38472392, 0.35723843, -0.18854792, 0.051022201, -0.00995),
    3: (6.8687, -0.31042418, 0.4804098, -0.77702096, 0.86045767, -0.64480874, 0.27106595, -0.054908553),
    4: (1.8298, -0.28340093, 0.42294151, -0.79315388, 1.0674365, -0.94946216, 0.4648869, -0.094117107),
    5: (8.255, -0.061563067, 0.02408125, -0.061385165, 0.076219517, -0.054440184, 0.018735653, -0.00342),
    6: (23.813, -0.077239121, 0.022745246, -0.063836738, 0.07754577, -0.052578053, 0.019605615, -0.00383),
    7: (-593.26, -0.071492158, -0.005553908, -0.061556143, 0.08422269, -0.051603657, 0.019422769, -0.00259),
    8: (11.4, -0.092496231, 0.056255346, -0.13278352, 0.099087141, 0.05070616, -0.081910625, 0.024388134),
    9: (-0.94107, 0.014874959, 0.046120935, -0.24935816, 0.39177296, -0.24068602, 0.053872197, -0.00172),
    10: (-0.71114, 0.085814685, -0.16869347, 0.1950128, -0.11187058, 0.041761797, -0.01033761, 0.00122),
    11: (-31.6, 0.14315857, -0.24011776, 0.15864504, -0.084369933, 0.023710616, -0.00256, -8.82e-05),
    12: (-32.794, 0.079761702, -0.074447659, 0.018115764, -0.00165, 7.49e-05, -7.58e-06, 8.59e-08),
    13: (-0.68294, -0.32953819, 0.14523811, -0.034580417, 0.004208879, -0.000125, -2.32e-05, 1.79e-06),
    14: (-0.72506, -0.30263312, 0.15730803, -0.065091656, 0.018177198, -0.0031, 0.000286, -1.08e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.045, 0.562, 1.555),  # 1
    (5.749, 0.104, None),
    (3.155, 0.23, 1.6355),
    (2.072, 0.322, None),
    (3.843, 0.422, 2.1951),  # 5
    (6.336, 0.19, None),
    (15.825, 0.61, 1.5449),
    (-4.725, 0.213, None),
    (-1.377, 0.311, 1.6355),
    (-1.881, 0.04, None),  # 10
    (2.371, 0.383, 1.5449),
    (1.902893, 0.346, None),
    (2.209708, 0.548, 1.9957),
    (1.804258, 0.276, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.43, None),  # 16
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
