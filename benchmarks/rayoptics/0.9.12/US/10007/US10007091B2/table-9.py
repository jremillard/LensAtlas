"""Miniature camera lens, 6 elements, 4.394 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.85262, 0.01775, 0.01309, -0.0033, -0.00078, 0.00447, -0.001),
    3: (-0.01054, -0.0541, 0.03217, 0.03593, -0.1031, 0.10606, -0.03949),
    4: (-17.0554, -0.13872, 0.1594, -0.06359, -0.0499, 0.09482, -0.04441),
    5: (-13.7146, -0.06149, 0.1331, -0.09271, 0.06907, -0.04623, 0.02061),
    6: (-89.9062, -0.06652, -0.05056, 0.02858, 0.05389, -0.14574, 0.07951),
    7: (-90.0, -0.05799, -0.0952, 0.01926, 0.01602, -0.01182, 0.00338),
    8: (3.98719, 0.05335, -0.1687, 0.14273, -0.06148, 0.02403, -0.00467),
    9: (0.0, -0.029, -0.06586, 0.06264, -0.01917, -0.00042, 0.00111),
    10: (-1.0241, -0.06409, -0.00445, -0.0001, 0.00054, -0.00202, 0.00074),
    11: (-0.69648, 0.0749, -0.02851, 0.01907, -0.0058, 0.00081, -4.7e-05),
    12: (0.0, -0.02202, 0.01379, -0.00097, -5.4e-05, 4.9e-06, 4.3e-07),
    13: (-17.1998, -0.03855, 0.00871, -0.00189, 0.00024, -1.9e-05, 7.4e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.361414, None),  # 1
    (1.845761, 0.547447, 1.669),
    (4.539083, 0.136004, None),
    (6.773884, 0.27, 1.643),
    (3.490992, 0.326584, None),  # 5
    (13.375805, 0.653316, 1.535),
    (-6.384412, 0.1581, None),
    (-2.927268, 0.295646, 1.643),
    (-5.270166, 0.294125, None),
    (-34.740008, 0.538441, 1.535),  # 10
    (-1.550474, 0.394455, None),
    (-2.712102, 0.516925, 1.535),
    (2.642322, 0.198183, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.805775, None),  # 15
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
