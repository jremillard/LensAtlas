"""Miniature camera lens, 6 elements, 5.5 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0902, 0.0034324, -0.023632, 0.075846, -0.14205, 0.16345, -0.11703, 0.050648, -0.012123, 0.0012242),
    3: (-97.9622, -0.023058, 0.017295, 0.014533, -0.038521, 0.030601, -0.0077251, -0.004002, 0.002995, -0.00053386),
    4: (58.6694, -0.063052, 0.056606, 0.01902, -0.10586, 0.14132, -0.10779, 0.050088, -0.013195, 0.0015549),
    5: (3.8422, -0.023497, 0.0028536, 0.28689, -1.0528, 2.1928, -2.7986, 2.1519, -0.91284, 0.16448),
    6: (98.0, -0.062307, 0.026535, -0.07012, 0.094107, -0.059227, -0.037564, 0.099343, -0.071137, 0.018338),
    7: (-99.0, -0.082998, 0.039784, -0.021394, -0.099916, 0.24739, -0.27322, 0.16693, -0.055002, 0.0076704),
    8: (77.3246, -0.11762, 0.066852, -0.049789, -0.016194, 0.059125, -0.048014, 0.02137, -0.0055437, 0.00064691),
    9: (0.0, -0.10882, 0.067407, -0.056067, 0.029027, -0.011954, 0.0066084, -0.0028383, 0.00061821, -5.1404e-05),
    10: (-10.3725, -0.057946, 0.0073038, 0.019548, -0.024909, 0.012449, -0.0033591, 0.00051536, -4.1198e-05, 1.2631e-06),
    11: (-0.7382, -0.0059862, -0.010475, 0.028958, -0.020821, 0.0075356, -0.0015475, 0.00018333, -1.1719e-05, 3.1377e-07),
    12: (-2.9012, -0.032014, 0.0096725, -0.001205, 0.00042592, -0.0001366, 2.2083e-05, -1.898e-06, 8.4529e-08, -1.5473e-09),
    13: (98.0, 0.029045, -0.021104, 0.006514, -0.0012229, 0.00014312, -1.0164e-05, 3.8394e-07, -4.3498e-09, -8.4451e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6296, None),  # 1
    (1.9349, 0.911, 1.55),
    (8.8072, 0.101, None),
    (11.2869, 0.3054, 1.67),
    (4.4692, 0.437, None),  # 5
    (171.8159, 0.4193, 1.55),
    (152.4722, 0.2955, None),
    (20.5835, 0.3363, 1.67),
    (41.7281, 0.5516, None),
    (21.8723, 0.8583, 1.55),  # 10
    (-2.4872, 0.4676, None),
    (-1.4842, 0.574, 1.54),
    (-37.8053, 0.559, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2247, None),  # 15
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
