"""Camera lens, 5 elements, 16.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.2689, 0.0031066, 1.4995e-05, 1.4642e-05, -7.1013e-06, 1.0394e-06, 1.3816e-07, -7.1223e-08, 6.987e-09, -2.0517e-10),
    2: (4.2657, 0.0022119, 0.00015488, -0.00023707, 0.00018983, -7.8489e-05, 1.627e-05, -1.7696e-06, 9.6744e-08, -2.0961e-09),
    3: (1.8619, -0.018755, 0.005799, -0.00056363, -4.8636e-05, -7.5982e-06, 9.1071e-06, -1.631e-06, 1.1572e-07, -2.959e-09),
    4: (-1.5658, -0.023834, 0.0069938, -0.00014318, -0.00038188, 6.9137e-05, 2.1439e-06, -7.5724e-07, -9.5703e-08, 1.3462e-08),
    5: (-13.8508, 0.0047189, -0.0028334, 0.0021884, -0.0014591, 0.0006348, -0.00021596, 4.7583e-05, -5.6538e-06, 2.7329e-07),
    6: (21.0162, -0.014887, 0.020864, -0.017393, 0.0097646, -0.0040832, 0.0011699, -0.000209, 2.0783e-05, -8.7866e-07),
    7: (99.0, -0.034053, 0.028382, -0.021207, 0.011769, -0.0048061, 0.0013612, -0.00024202, 2.3844e-05, -9.8932e-07),
    8: (0.0845, -0.012546, 0.0053204, -0.0012084, -9.0793e-05, 0.00051555, -0.00034432, 0.00011279, -1.8778e-05, 1.2507e-06),
    9: (99.0, -0.0075324, 9.8351e-05, 0.00012629, -7.0277e-05, 3.3547e-05, -1.1149e-05, 2.3109e-06, -2.5904e-07, 1.1819e-08),
    10: (99.0, -0.007375, -0.00019509, 0.00024336, -0.00011956, 3.8064e-05, -7.8616e-06, 9.9044e-07, -6.6491e-08, 1.7018e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.9951, 1.7, 1.54),  # 1
    (-16.0349, 0.217, None),
    (-188.5885, 0.6351, 1.65),
    (3.789, 0.83, None),
    (7.6389, 0.9859, 1.68),  # 5
    (-12.7547, 0.04, None),
    (27.5911, 1.0233, 1.62),
    (3.6817, 2.5554, None),
    (60.5517, 0.8043, 1.54),
    (-146.9888, 6.3494, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.1703, None),  # 12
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
