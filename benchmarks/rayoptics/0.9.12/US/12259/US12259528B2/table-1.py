"""Miniature camera lens, 7 elements, 6.694 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.23816, -0.01569, 0.052847, -0.10806, 0.13125, -0.099057, 0.046872, -0.013524, 0.0021747, -0.00014953),
    2: (0.0, -0.01462, 0.043512, -0.092271, 0.12486, -0.10733, 0.058721, -0.019828, 0.0037721, -0.0003095),
    3: (0.0, -0.010574, 0.021146, -0.036394, 0.055857, -0.055854, 0.035342, -0.013639, 0.0029401, -0.00027084),
    4: (0.0, -0.010644, 0.044671, -0.11188, 0.1966, -0.21634, 0.14834, -0.061382, 0.014, -0.0013431),
    5: (0.0, -0.013823, -0.037298, 0.094431, -0.14973, 0.15024, -0.096578, 0.038315, -0.0085241, 0.00081709),
    6: (0.0, -0.093581, 0.053395, 0.04462, -0.13885, 0.15012, -0.092406, 0.033414, -0.0065649, 0.00053963),
    7: (0.0, -0.099271, 0.073169, -0.059744, 0.05533, -0.049155, 0.030136, -0.011535, 0.0024885, -0.00023048),
    8: (0.0, -0.02838, -0.0071678, 0.011256, -0.0077945, 0.0031351, -0.00088307, 0.00018121, -2.3116e-05, 1.4444e-06),
    9: (0.0, -0.0036364, -0.0030421, 0.00083788, 0.00065205, -0.00071671, 0.0002755, -5.5474e-05, 5.7771e-06, -2.4172e-07),
    10: (0.0, -0.035983, 0.0094685, -0.00082798, -0.00015598, 5.6917e-05, -8.6645e-06, 8.2594e-07, -4.8166e-08, 1.2746e-09),
    11: (-0.75821, -0.027128, -0.0036297, 0.0012341, -0.00026618, 4.8361e-05, -5.4516e-06, 3.4633e-07, -1.1488e-08, 1.5535e-10),
    12: (0.0, 0.017962, -0.01621, 0.0043895, -0.00075133, 8.7271e-05, -6.8045e-06, 3.367e-07, -9.4133e-09, 1.1193e-10),
    13: (0.0, -0.044594, 0.0111, -0.0015051, 0.00013663, -8.7686e-06, 4.0194e-07, -1.2688e-08, 2.4758e-10, -2.2379e-12),
    14: (-15.49, -0.026684, 0.0053626, -0.00083954, 9.4192e-05, -7.4283e-06, 4.0039e-07, -1.3966e-08, 2.8275e-10, -2.5104e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.341, 0.948, 1.4959),  # 1
    (8.519, 0.19, None),
    (41.558, 0.31, 1.6359),
    (13.85, 0.456, None),
    (-9.359, 0.467, 1.5438),  # 5
    (-10.417, 0.036, None),
    (24.551, 0.38, 1.67),
    (32.494, 0.74, None),
    (-1152.746, 0.417, 1.5661),
    (56.296, 0.318, None),  # 10
    (3.161, 0.578, 1.5438),
    (6.305, 1.073, None),
    (-10.688, 0.623, 1.5438),
    (3.971, 0.335, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.522, None),  # 16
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
