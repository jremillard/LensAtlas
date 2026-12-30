"""Camera lens, 6 elements, 11.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.353382, -0.000793217, -0.00012297, -2.4e-05, -7e-06, -3.18776e-07, -1.18015e-07, -2.91933e-08, -5.54449e-09, 0.0),
    2: (-17.1322, -0.00107763, -0.000165821, -5.7e-05, -1.8e-05, -2.94051e-07, -3.00018e-07, -1.52484e-07, 0.0, 0.0),
    3: (-0.929856, 0.000516129, -8.8e-05, -3.6e-05, -2.1e-05, -3.38616e-07, 3.5046e-08, 2.91671e-09, -2.31024e-08, -2.14737e-08),
    4: (0.967621, -0.000168969, -4.4e-05, -1.3e-05, -6e-06, -1.83511e-08, 1.65326e-08, 5.24786e-09, -5.09835e-09, -6.3686e-09),
    5: (-2.11701, -0.000671369, -3.6e-05, 3.1e-05, 1.3e-05, 3.31741e-07, -2.4946e-08, -7.75734e-09, 3.64199e-08, 4.45191e-08),
    6: (-0.872503, 0.00109383, -6.5e-05, 6.4e-05, 7e-06, -1e-06, 2.28963e-07, 2.93784e-07, 1.13733e-07, 4.02892e-09),
    9: (-7.57229, 0.00453908, -0.000294497, -0.000175234, 3.6e-05, 1.2e-05, 3e-06, -1.80589e-07, -2.75508e-07, -9.19668e-09),
    10: (-5.12786, 0.00185288, -0.00128095, -0.000101758, 9.8e-05, -2e-06, 1e-06, 1e-06, 7.15708e-08, -7.85126e-08),
    11: (3.40293, -0.0194765, -0.00190047, 0.000562572, 5.7e-05, 1.8e-05, 6e-06, -1e-06, 1e-06, -4.86333e-07),
    12: (10.6844, -0.030051, 0.00251932, -0.000371327, -3.45786e-06, 1.51634e-06, -4.54979e-07, -9.78721e-09, -3.781e-08, -6.28419e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.2374, 0.9686, 1.535),  # 1
    (12.9695, 0.8275, None),
    (-5.5467, 1.5, 1.535),
    (-6.2484, 0.4032, None),
    (6.0019, 0.6623, 1.535),  # 5
    (-5.0664, 0.1, None),
    (-5.0564, 1.3198, 1.847),
    (-16.1505, 0.5186, None),
    (-4.3212, 1.0653, 1.661),
    (-3.7149, 0.7537, None),  # 10
    (-5.761, 1.3189, 1.535),
    (6.6345, 1.9842, None),
    (0.0, 0.11, 1.517),
    (0.0, 1.7944, None),  # 14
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
