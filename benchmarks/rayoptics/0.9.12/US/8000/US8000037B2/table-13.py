"""Miniature camera lens, 4 elements, 2.77 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2686, -0.03992, -0.4442, 1.859, -2.973, -11.04, 32.52, -23.51, 28.24, 18.33),
    2: (-63.99, -0.02288, -0.4353, 2.971, -12.62, -1.071, 52.35, 19.76, -41.02, -370.1),
    3: (-358.4, -0.5755, 0.7009, -5.609, 3.091, 14.5, 6.222, -113.7, -91.63, -280.1),
    4: (-1000.0, 0.09811, -0.1086, 0.04361, 0.003162, -0.007185, -0.00128, 0.0009964, 0.0001789, -6.126e-05),
    5: (-1.864, 0.1615, -0.02703, -0.002786, 9.852e-05, 0.0005477, -7.008e-05, 0.0, 0.0, 0.0),
    8: (-1000000000.0, 0.2583, -0.3376, 0.1484, -0.01819, -0.004895, 0.0006521, 0.0003346, 4.016e-05, -2.832e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.973, 0.684, 1.507),  # 1
    (6.025, 0.441, None),
    (-6.278, 1.255, 1.574),
    (-55.007, 0.236, None),
    (-1.865, 0.05, 1.574),  # 5
    (0.0, 0.325, 1.487),
    (0.0, 0.13, 1.574),
    (3.668, 0.06, None),  # 8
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
