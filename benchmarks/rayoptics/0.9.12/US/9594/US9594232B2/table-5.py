"""Camera lens, 6 elements, 10.62 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.32, 0.001132, -0.000207, -4.32e-06, 5.37e-08, -2.65e-08, 0.0),
    2: (0.0, 0.0023, -0.00058, 2.38e-05, -1.51e-06, 4.77e-08, 0.0),
    3: (-7.88, -0.00192, -0.000195, 2.12e-05, -2.01e-06, 6.13e-08, 0.0),
    4: (-4.54, -0.00149, -0.000103, 1.82e-05, -1.69e-06, 4.79e-08, 0.0),
    5: (0.0, 0.000434, -0.000257, 1.37e-05, -2.68e-07, 6.44e-09, 0.0),
    6: (-10.35, -0.00336, 9e-05, 1.23e-06, -5.17e-07, 2e-08, 0.0),
    7: (-0.41, -0.00503, 0.000216, -4.47e-06, 9.9e-08, -6.5e-09, 0.0),
    8: (-5.66, 0.000822, -0.000158, 1.31e-05, -4.9e-07, 5.1e-09, 0.0),
    9: (2.34, 0.00282, -0.000233, 2.8e-05, -1.56e-06, 9.95e-09, 8.52e-10),
    10: (-4.24, -0.00193, -5.7e-05, 2.51e-05, -1.18e-06, -1.78e-08, 1.42e-09),
    11: (0.0, -0.00369, -0.000279, 6.02e-05, -4.58e-06, 1.53e-07, -1.9e-09),
    12: (-7.31, -0.00383, 0.0002, -7.71e-06, 1.61e-07, -1.73e-09, 7.16e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.61, 0.92, 1.62),  # 1
    (30.25, 0.1, None),
    (4.48, 0.4, 1.61),
    (3.21, 0.76, None),
    (20.0, 2.28, 1.535),  # 5
    (-5.18, 0.1, None),
    (5.98, 0.85, 1.64),
    (3.63, 2.14, None),
    (-10.3, 1.92, 1.535),
    (-2.65, 0.15, None),  # 10
    (-168.01, 1.59, 1.535),
    (2.92, 1.14, None),
    (0.0, 0.3, 1.5233),
    (0.0, 0.4, None),
    (0.0, 0.5, 1.5167),  # 15
    (0.0, 1.2, None),  # 16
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
