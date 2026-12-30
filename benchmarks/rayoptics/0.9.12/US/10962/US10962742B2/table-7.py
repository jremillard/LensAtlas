"""Camera lens, 8 elements, 4.03 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.011533, 0.03117, -0.12612, 0.31584, -0.50242, 0.48896, -0.28916, 0.094321, -0.013002),
    2: (0.0, -0.030787, 0.051476, 0.036245, -0.37721, 1.1854, -2.0794, 2.0419, -1.0526, 0.21933),
    3: (0.0, -0.03321, 0.093265, -0.26687, 0.72154, -1.2672, 1.3839, -0.95328, 0.40952, -0.08996),
    4: (0.0, -0.074928, 0.12154, -0.22441, 0.44768, -0.85984, 1.233, -1.1135, 0.57429, -0.13387),
    6: (0.0, -0.13432, 0.25135, -0.18487, -0.37184, 1.8769, -3.9651, 4.8281, -3.2108, 0.88993),
    7: (0.0, -0.082457, 0.17849, 0.087396, -1.5655, 6.0354, -13.26, 17.437, -12.621, 3.8607),
    8: (0.0, -0.077137, 0.062936, -0.49079, 1.8172, -4.8462, 8.3279, -8.687, 4.9438, -1.1469),
    9: (0.0, -0.13508, 0.19068, -0.96645, 2.8631, -5.9531, 7.9883, -6.5192, 2.9673, -0.58983),
    10: (0.0, -0.23486, 0.14788, -0.16731, 0.062126, 0.1257, -0.47388, 0.81735, -0.61531, 0.16366),
    11: (0.0, -0.2089, 0.05642, 0.14968, -0.38462, 0.45707, -0.32105, 0.14577, -0.042647, 0.0061526),
    12: (0.0, -0.084236, -0.14184, 0.34006, -0.44069, 0.3536, -0.17123, 0.042762, -0.003088, -0.00036535),
    13: (0.0, -0.073155, -0.079573, 0.14445, -0.13725, 0.066653, -0.0077247, -0.0079014, 0.0036325, -0.00046245),
    14: (0.0, -0.10624, 0.039437, -0.089113, 0.13939, -0.13728, 0.084747, -0.032984, 0.0074272, -0.00071832),
    15: (0.0, -0.074556, 0.055139, -0.080791, 0.096396, -0.065147, 0.025853, -0.0060045, 0.00075546, -3.9771e-05),
    16: (0.0, -0.19481, 0.14992, -0.072975, 0.028996, -0.0084317, 0.0016299, -0.00019673, 1.3449e-05, -3.9923e-07),
    17: (0.0, -0.11794, 0.088818, -0.047317, 0.017298, -0.0043334, 0.00072392, -7.6633e-05, 4.6342e-06, -1.2162e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.82, 0.2654, 1.55),  # 1
    (1.8238, 0.05, None),
    (1.787, 0.5525, 1.55),
    (19.8177, 0.063, None),
    (0.0, 0.05, None),  # 5
    (4.8398, 0.2, 1.67),
    (2.4608, 0.2598, None),
    (22.7846, 0.3789, 1.55),
    (-11.9944, 0.178, None),
    (-9.6585, 0.3005, 1.67),  # 10
    (-24.1364, 0.26, None),
    (16.6803, 0.3958, 1.55),
    (-79.3095, 0.0696, None),
    (245.6637, 0.4949, 1.55),
    (-1.6863, 0.3797, None),  # 15
    (-2.889, 0.2305, 1.54),
    (1.7138, 0.1961, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4403, None),  # 19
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
