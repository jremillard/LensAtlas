"""Miniature camera lens, 4 elements, 5.001 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.0472, -0.0096548, -0.015315, 0.019948, -0.034751, 0.023348, -0.008245, 0.0),
    4: (-22.1, 0.032298, -0.040423, 0.037414, -0.038987, 0.020025, -0.0051452, 0.0),
    6: (0.1442, -0.070031, -0.13513, 0.68709, -1.5674, 1.9141, -0.95355, 0.0),
    7: (0.4237, -0.14729, -0.1456, 0.60604, -1.6617, 2.2517, -1.3353, 0.0),
    8: (1.0, -0.31556, -0.28172, 0.51999, -1.6965, 2.4775, -1.8301, 0.0),
    9: (-23.9098, -0.12571, -0.041381, 0.12638, 0.0091866, -0.073151, 0.029401, 0.0),
    10: (1.0, -0.035227, 0.048773, -0.018465, 0.0034981, -0.00034462, 1.6716e-05, -3.1553e-07),
    11: (-99.0, -0.071113, 0.025238, -0.0083363, 0.0012339, -9.133e-05, 3.4679e-06, -5.5075e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.21, 1.516),  # 1
    (0.0, 0.05, None),
    (1.4406, 0.6444, 1.537),
    (4.019, 0.4342, None),
    (0.0, 0.2667, None),  # 5
    (2.0233, 0.2539, 1.537),
    (2.0232, 0.4771, None),
    (-20.6784, 0.2415, 1.622),
    (5.5811, 0.9394, None),
    (-6.9237, 0.4265, 1.537),  # 10
    (33.1379, 0.8636, None),  # 11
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
