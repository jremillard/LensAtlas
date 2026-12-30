"""Miniature camera lens, 7 elements, 5.17 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.855, -0.020444, -0.0013646, -0.0078171, 0.013865, -0.012026, 0.0058821, -0.0016473, 0.00024847, -1.5701e-05),
    3: (-0.6991, -0.036969, -0.00982, -0.0030701, 0.013274, -0.01265, 0.00665, -0.0020068, 0.00032441, -2.1751e-05),
    4: (-0.0084, -0.0080942, -0.010621, -0.0019794, 0.0067249, -0.0064733, 0.0037973, -0.0012716, 0.00022013, -1.5363e-05),
    5: (-99.0, -0.013054, 0.022679, -0.038854, 0.030954, -0.015159, 0.0049303, -0.0010647, 0.00013884, -8.2129e-06),
    6: (-0.0643, -0.077057, 0.035752, -0.023332, 0.0066533, 0.0052028, -0.0057182, 0.002258, -0.00042384, 3.1759e-05),
    7: (-0.0055, -0.075084, 0.023249, -0.006992, -0.0022252, 0.0046751, -0.0029549, 0.00089974, -0.00012913, 6.3347e-06),
    8: (-99.0, -0.012592, 0.011948, -0.028849, 0.036705, -0.029609, 0.015002, -0.0046617, 0.00081085, -6.0565e-05),
    9: (-1.3832, -0.033754, 0.02084, -0.01236, -0.0019145, 0.0067905, -0.0039563, 0.0011191, -0.00016175, 9.5822e-06),
    10: (-0.915, 0.024676, 0.0058128, -0.017988, 0.014953, -0.0063538, 0.0016511, -0.00026755, 2.4865e-05, -1.0105e-06),
    11: (-0.3794, -0.015634, 0.010314, -0.0034495, 0.0017552, -0.00076955, 0.00022781, -4.0147e-05, 3.89e-06, -1.6435e-07),
    12: (-1.6222, -0.01919, 0.0014535, -0.0018357, 0.00014761, 0.00014149, -5.5676e-05, 8.7627e-06, -6.2601e-07, 1.6605e-08),
    13: (-1.2603, 0.029957, -0.021893, 0.0050649, -0.00059048, 2.7925e-06, 1.1044e-05, -1.7281e-06, 1.1366e-07, -2.8128e-09),
    14: (-1.0099, -0.14531, 0.040281, -0.009327, 0.0020106, -0.00032584, 3.5032e-05, -2.3704e-06, 9.1981e-08, -1.5591e-09),
    15: (-0.948, -0.16515, 0.056715, -0.016748, 0.0037133, -0.00058058, 6.0481e-05, -3.9265e-06, 1.4232e-07, -2.1879e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2369, None),  # 1
    (3.0716, 0.3048, 1.57),
    (2.8729, 0.2416, None),
    (2.8314, 0.7994, 1.55),
    (1000.0, 0.05, None),  # 5
    (2.6034, 0.2485, 1.68),
    (1.9352, 0.6784, None),
    (-121.778, 1.0473, 1.55),
    (-4.197, 0.1471, None),
    (-2.0702, 0.5304, 1.68),  # 10
    (-3.1639, 0.05, None),
    (2.026, 0.4971, 1.55),
    (2.743, 0.7818, None),
    (1.9674, 0.4728, 1.54),
    (1.403, 0.4038, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.8397, None),  # 17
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
