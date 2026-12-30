"""Miniature camera lens, 8 elements, 9.63 mm, f/2.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.47  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0466, 0.00016119, -0.00025157, 0.0001033, 8.4814e-05, -0.00010953, 5.0786e-05, -1.2402e-05, 1.5886e-06, -8.6559e-08),
    3: (2.1277, -0.0083738, 0.010966, -0.0081343, 0.0037985, -0.00098982, 0.00012472, -3.1161e-06, -7.0352e-07, 3.9078e-08),
    4: (12.7333, -0.0065049, 0.013386, -0.010527, 0.0057366, -0.0020279, 0.00049289, -8.5332e-05, 9.6754e-06, -5.1509e-07),
    5: (1.8682, -0.00056304, 0.0078769, -0.007034, 0.0059339, -0.0033254, 0.0012728, -0.00029445, 3.5208e-05, -1.529e-06),
    6: (17.1463, -0.010237, 0.0046143, -0.0035853, 0.0043183, -0.0028722, 0.001227, -0.0003058, 3.9198e-05, -1.9302e-06),
    7: (17.5167, -0.0077308, -0.00047151, 0.0063386, -0.0082798, 0.0069294, -0.0034921, 0.0010554, -0.00017609, 1.252e-05),
    8: (50.0, -0.013012, -0.0087616, 0.007185, -0.0059295, 0.0035435, -0.0013272, 0.00029771, -3.6302e-05, 1.744e-06),
    9: (15.5874, -0.019604, 0.0034476, -0.0061647, 0.0039032, -0.0022053, 0.0010999, -0.00034508, 5.6281e-05, -3.713e-06),
    10: (4.7951, -0.030498, 0.0129, -0.0074333, 0.0024584, -0.0010317, 0.00058643, -0.0002039, 3.3938e-05, -2.1536e-06),
    11: (50.0, -0.029932, 0.010859, -0.0064995, 0.0033213, -0.0014241, 0.00044646, -9.0585e-05, 1.0259e-05, -4.8028e-07),
    12: (-58.026, -0.027623, -0.0012285, 0.0034539, -0.0020673, 0.00063701, -0.00011243, 1.1357e-05, -6.2422e-07, 1.6074e-08),
    13: (50.0, -0.024962, -0.0013385, 0.0033309, -0.0015653, 0.00041057, -6.2811e-05, 5.5768e-06, -2.6777e-07, 5.401e-09),
    14: (1.3581, -0.0027884, -0.011878, 0.0033476, -0.00057311, 6.5455e-05, -4.6771e-06, 1.9606e-07, -4.3537e-09, 3.8982e-11),
    15: (27.8293, 0.01249, -0.014021, 0.0037704, -0.00063937, 7.4818e-05, -5.8354e-06, 2.8416e-07, -7.7469e-09, 8.9925e-11),
    16: (-1.2699, -0.006595, 0.0012848, -4.6981e-05, -2.9094e-06, 3.7224e-07, -1.774e-08, 4.6433e-10, -6.5941e-12, 3.9783e-14),
    17: (50.0, -0.017256, 0.0032104, -0.00040046, 3.3461e-05, -1.9173e-06, 7.4914e-08, -1.905e-09, 2.8215e-11, -1.8298e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.1445, None),  # 1
    (2.8255, 1.2572, 1.55),
    (12.1629, 0.05, None),
    (15.6232, 0.33, 1.68),
    (5.9032, 0.2725, None),  # 5
    (9.6462, 0.4197, 1.55),
    (11.0927, 0.5435, None),
    (83.1, 0.33, 1.57),
    (26.8408, 0.1184, None),
    (49.7562, 0.4198, 1.68),  # 10
    (99.065, 0.7913, None),
    (27.0876, 0.4163, 1.57),
    (175.6577, 0.9427, None),
    (8.2987, 0.448, 1.55),
    (25.9844, 1.2106, None),  # 15
    (-4.058, 0.3637, 1.54),
    (63.0299, 0.5417, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9271, None),  # 19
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
