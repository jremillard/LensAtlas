"""Wide-angle lens, 7 elements, 2.09 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.00016704, 0.00097364, -0.00024392, 3.1866e-05, -2.431e-06, 1.0176e-07, -1.7685e-09, -2.818e-12, 0.0),
    2: (0.0, -0.0021898, -0.011934, 0.046142, -0.07721, 0.075368, -0.043963, 0.015182, -0.0028649, 0.0002285),
    3: (0.0, 0.00079467, -4.2826e-05, 0.0014061, -0.00089454, 0.00029104, -7.4923e-05, 8.6561e-06, 0.0, 0.0),
    4: (0.0, 0.036048, 0.0031236, 0.00021838, 0.00318, -0.0063541, 0.0029098, -0.00025711, -6.4584e-05, 0.0),
    5: (0.0, 0.016008, -0.0013878, 0.0041012, -0.0046413, 0.0017625, -0.00018217, -1.7674e-05, 0.0, 0.0),
    6: (0.0, 0.03161, -0.016195, 0.0091215, -0.00472, 0.0019908, -0.00050618, 5.6947e-05, 0.0, 0.0),
    8: (0.0, -0.026513, 0.013797, -0.012822, -0.000144, -0.0026231, 0.0058306, -0.0024621, 0.0, 0.0),
    9: (0.0, -0.11012, 0.071913, -0.059449, 0.025522, -0.0075209, 0.0020107, -0.00048318, 0.0, 0.0),
    10: (0.0, -0.016749, 0.0067069, 0.004836, -0.0049163, -0.00045795, 0.0015052, -0.00034626, 0.0, 0.0),
    11: (0.0, -0.031747, 0.061499, -0.058467, 0.031826, -0.011924, 0.0023888, -1.7737e-05, -3.623e-05, 0.0),
    12: (0.0, -0.099424, 0.086422, -0.063718, 0.026953, -0.010307, 0.0030802, -0.00036392, 2.9686e-06, -4.1194e-06),
    13: (0.0, -0.070388, 0.058054, -0.02742, 0.005405, 0.00038063, -0.00032301, 3.733e-05, 0.0, 0.0),
    14: (0.0, -0.05134, 0.029286, -0.0087017, 0.0015805, -0.00017469, 1.0752e-05, -2.6292e-07, -9.9545e-10, -1.5925e-10),
    15: (0.0, -0.047345, 0.017179, -0.0049112, 0.0011325, -0.00017398, 1.5083e-05, -5.342e-07, -2.1661e-09, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.7343, 0.5776, 1.76),  # 1
    (1.8853, 1.0546, None),
    (5.5704, 1.4078, 1.67),
    (3.9336, 0.3779, None),
    (4.6894, 1.7746, 1.8),  # 5
    (-2.5842, 0.03, None),
    (0.0, 0.2744, None),
    (3.0465, 0.4, 1.6),
    (1.685, 0.3509, None),
    (4.4855, 1.1833, 1.54),  # 10
    (-2.3047, 0.03, None),
    (-9.0564, 0.4, 1.6),
    (4.1734, 0.5459, None),
    (5.0786, 0.7353, 1.54),
    (5.3708, 0.6079, None),  # 15
    (0.0, 0.21, 1.53),
    (0.0, 0.480632, None),  # 17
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
