"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.41, table 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (13.473834, 8.8550696e-06, -5.7664913e-09, 2.9296661e-12, -7.8309191e-16),
    2: (4.2982702, 8.1290164e-06, -5.3926748e-09, 9.480099e-13, -3.0769234e-16),
    18: (-477.9082, -2.0262712e-05, 1.0108995e-08, 9.7495111e-12, -8.7215662e-15),
    19: (0.64989954, 5.5940936e-06, 1.5675433e-08, -1.7502264e-11, 1.4562672e-14),
    20: (2.4816351, 4.3202701e-05, -5.4082587e-08, 3.5894315e-11, -1.2801643e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (77.045, 13.427, None),
    (67.366, 3.0, 1.51877),
    (25.86, 9.0, None),
    (38.558, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-82.0, 2.7, 1.51877),
    (500.0, 0.80331, None),
    (42.628, 5.7, 1.8553),
    (-1000.0, 0.8744, None),  # 10
    (2334.3, 4.9, 1.83945),
    (-49.0, 9.0752, None),
    (-27.05, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-38.38, 5.7685, None),  # 15
    (48.639, 17.5, 1.62293),
    (-103.32, 9.8488, None),
    (502.17, 8.7, 1.49345),
    (-39.0, 9.7504, None),
    (-58.498, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 3.24, 1.44712),
    (0.0, 0.9, 1.51877),
    (0.0, 5.5, 1.44712),
    (0.0, 4.1, 1.46624),  # 25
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
