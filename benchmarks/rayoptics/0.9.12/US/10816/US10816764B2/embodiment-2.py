"""Miniature camera lens, 7 elements, 3.906 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.3425, -0.038126, 0.0027636, 0.0080368, -0.043598, 0.048897, -0.021067, -0.0034718),
    2: (-2.5669, 0.011501, -0.048298, 0.014109, 0.011033, -0.024669, 0.0018517, -0.001474),
    3: (-0.58638, -0.016408, -0.012322, 0.015695, -0.021831, 0.0041607, 0.0012124, -0.0015277),
    4: (-65.406, -0.048083, 0.02022, -0.022796, 0.037929, -0.024941, 0.00081567, 0.0023966),
    5: (-10.272, -0.048587, -0.00052409, 0.029727, 0.007647, -0.0062456, 0.00063227, -0.0011287),
    6: (-3.7895, -0.060013, 0.0093245, -0.0014866, 0.0099426, 0.0096372, -0.002789, 0.0012431),
    7: (3.1323, -0.10134, 0.0025773, -0.0070325, 0.0068931, -9.86e-05, 0.0040771, -0.00076784),
    8: (-14.137, -0.07459, 0.025437, -0.0064477, 0.002011, 0.00024824, -8.0643e-06, -1.5855e-05),
    9: (2.8605, -0.0068478, 0.020742, -0.0044961, 0.00014694, -0.00034867, -5.2833e-05, 2.1205e-05),
    10: (-4.1569, -0.055153, 0.035475, -0.0043035, -0.00059726, -8.1197e-05, 6.3244e-06, 2.8704e-06),
    11: (0.0, -0.030914, 0.0012013, 0.00029529, 7.9735e-06, -1.3139e-05, -1.4576e-06, -2.4817e-07),
    12: (-0.95365, -0.02149, -0.0037668, 0.00058396, -6.0152e-05, -9.0894e-07, 8.91e-08, 1.6915e-08),
    13: (-5.2667, -0.035748, 0.0032907, -0.00022486, 3.0263e-05, 4.6848e-06, -8.4588e-07, 6.6262e-09),
    14: (-4.3994, -0.037986, 0.0045673, 3.9943e-05, -1.356e-05, -3.9932e-06, 4.379e-07, -1.3682e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.387, 0.207, 1.6509),  # 1
    (1.105, 0.08, None),
    (1.711, 0.532, 1.5352),
    (8.911, 0.073, None),
    (5.089, 0.318, 1.755),  # 5
    (12.146, 0.497, None),
    (-4.54, 0.595, 1.8211),
    (-7.849, 0.365, None),
    (-3.97, 0.672, 1.5346),
    (-0.99, 0.03, None),  # 10
    (5.46, 0.362, 1.5346),
    (2.912, 0.045, None),
    (1.886, 0.245, 1.6509),
    (0.857, 0.677, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
