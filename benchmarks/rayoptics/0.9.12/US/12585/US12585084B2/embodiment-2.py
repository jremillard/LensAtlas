"""Miniature camera lens, 6 elements, 1.298 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-29.9356, 0.011027, -0.003875, 0.00078382, -0.00010528, 9.478e-06, -5.607e-07, 2.0717e-08, -4.1623e-10, 2.8553e-12),
    4: (-0.201384, 0.033649, -0.0035497, -0.0069439, 0.0067533, -0.0034451, 0.0011001, -0.00021763, 2.4367e-05, -1.1776e-06),
    7: (8.21968, -0.006475, 0.0046953, -0.014172, 0.027424, -0.029595, 0.018997, -0.0068492, 0.0012762, -0.00012007),
    8: (-2.33449, -0.29313, 0.83252, -2.1691, 4.3676, -6.108, 5.5637, -3.1347, 0.98789, -0.13279),
    9: (-2.33449, -0.29313, 0.83252, -2.1691, 4.3676, -6.108, 5.5637, -3.1347, 0.98789, -0.13279),
    10: (-76.3229, -0.038589, 0.067495, -0.070199, 0.04883, -0.022477, 0.0066059, -0.0011658, 0.00010935, -3.5106e-06),
    11: (-5.9536, -0.029831, 0.024726, -0.015701, 0.0070029, -0.0020783, 0.00039929, -4.6811e-05, 3.1553e-06, -1.3e-07),
    12: (-5.67525, -0.0021879, -0.0048819, 0.0038996, -0.0017972, 0.00049804, -7.8063e-05, 6.8095e-06, -2.844e-07, -2.6641e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.617, 2.082, 1.71),  # 1
    (3.395, 3.988, None),
    (-5.786, 0.934, 1.537),
    (2.353, 1.594, None),
    (5.081, 3.717, 1.8931),  # 5
    (-8.788, 0.464, None),
    (5.024, 1.081, 1.537),
    (-2.352, 0.0, None),
    (-2.352, 0.258, 1.661),
    (5.119, 0.357, None),  # 10
    (2.487, 1.834, 1.537),
    (-4.923, 0.512, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.146, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 1.518, None),  # 16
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
