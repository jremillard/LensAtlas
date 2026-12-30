"""Wide-angle lens, 6 elements, 3.209 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (2.363, -0.021677, -0.066161, 0.15102, -0.35451, 0.55995, -0.5412, 0.31512, -0.10255, 0.014305),
    2: (1.0548, 0.039676, -0.24193, 1.3752, -5.5038, 13.896, -21.893, 21.048, -11.271, 2.5647),
    3: (-25.717, 0.016608, -0.048645, -0.5401, 2.8261, -7.8722, 13.698, -14.675, 8.8659, -2.3074),
    4: (1.7977, 0.09373, -0.54882, 2.1863, -7.4796, 18.991, -31.369, 30.813, -15.376, 2.6056),
    6: (-5.508, 0.11005, -0.33374, 0.26718, 3.2093, -19.095, 53.632, -85.315, 73.738, -26.949),
    7: (1.5718, -0.10125, 0.54029, -1.6788, 2.6524, -0.066467, -7.7676, 14.581, -11.932, 3.8188),
    8: (95.0, -0.25617, 0.83046, -2.4899, 5.2073, -7.0624, 6.028, -2.7858, 0.36107, 0.10877),
    9: (-1.8515, -0.12328, 0.34258, -0.57894, 0.7719, -0.83452, 0.85389, -0.74297, 0.40775, -0.098066),
    10: (27.8912, -0.056523, -0.00078366, 0.055946, -0.19781, 0.42773, -0.49531, 0.32702, -0.11784, 0.017996),
    11: (-1.4359, -0.019864, -0.04781, 0.0062291, 0.15898, -0.31048, 0.29069, -0.13521, 0.028727, -0.0020162),
    12: (0.8253, -0.27178, 0.17859, 0.028483, -0.13823, 0.13207, -0.067268, 0.019511, -0.0030461, 0.00019993),
    13: (-8.8422, -0.18661, 0.16428, -0.10709, 0.04963, -0.016093, 0.0035393, -0.00050141, 4.1249e-05, -1.4973e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.5612, 0.24, 1.546),  # 1
    (1.9036, 0.4498, None),
    (-4.2216, 0.3347, 1.645),
    (-4.2274, 0.05, None),
    (0.0, 0.05, None),  # 5
    (1.9763, 0.7569, 1.546),
    (-1.9214, 0.05, None),
    (-60.6008, 0.28, 1.645),
    (2.3037, 0.4383, None),
    (-61.7316, 0.7288, 1.536),  # 10
    (-1.4931, 0.5073, None),
    (-2.56, 0.384, 1.536),
    (1.85, 0.3182, None),
    (0.0, 0.212, 1.517),
    (0.0, 0.4, None),  # 15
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
