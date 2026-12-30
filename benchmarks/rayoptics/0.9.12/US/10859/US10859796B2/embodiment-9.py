"""Miniature camera lens, 6 elements, 3.72 mm, f/1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.9839, 0.054661, 0.020126, -0.10234, 0.19923, -0.21979, 0.12442, -0.029404),
    2: (-16.7356, -0.11236, 0.18584, -0.13845, -0.02393, 0.12707, -0.090198, 0.019613),
    3: (-48.9304, -0.19766, 0.44557, -0.34579, -0.092077, 0.45219, -0.35421, 0.091892),
    4: (-13.2966, 0.033993, 0.17743, -0.17989, 0.18027, -0.26894, 0.34322, -0.15499),
    5: (65.9686, -0.10733, 0.074068, -0.40322, 1.0092, -1.3669, 0.94378, -0.24627),
    6: (-80.0, -0.062493, -0.06977, 0.15363, -0.29558, 0.32357, -0.18233, 0.043273),
    7: (-40.7286, 0.028019, 0.0062693, -0.048186, 0.035442, -0.015537, 0.0032405, -0.00017281),
    8: (-9.6417, -0.04552, 0.072976, -0.094583, 0.081151, -0.037846, 0.0087795, -0.00080679),
    9: (-80.0, 0.13842, -0.26811, 0.15291, -0.044325, 0.0075135, -0.00071773, 2.7922e-05),
    10: (-64.3454, 0.19802, -0.35615, 0.22605, -0.07714, 0.01518, -0.0016042, 6.9694e-05),
    11: (-38.7425, -0.19383, 0.015184, 0.052852, -0.027222, 0.0060493, -0.0006555, 2.8332e-05),
    12: (-6.0125, -0.18885, 0.12297, -0.048187, 0.011149, -0.0015087, 0.00010826, -3.0459e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8333, 0.5457, 1.74),  # 1
    (6.9467, 0.0762, None),
    (5.8096, 0.24, 1.67),
    (2.2441, 0.437, None),
    (9.5092, 0.5589, 1.55),  # 5
    (-41.1238, 0.5558, None),
    (-10.3435, 0.4835, 1.55),
    (-1.771, 0.03, None),
    (-28.4596, 0.35, 1.65),
    (-18.2018, 0.042, None),  # 10
    (2.4665, 0.33, 1.54),
    (0.9816, 0.5538, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
