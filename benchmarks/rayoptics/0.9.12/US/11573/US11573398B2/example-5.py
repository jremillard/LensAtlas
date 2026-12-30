"""Miniature camera lens, 6 elements, 5.53 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0789, -6.6847e-05, -0.0067733, 0.025174, -0.050044, 0.058073, -0.040869, 0.017003, -0.0038381, 0.00035442),
    3: (-96.8411, -0.026749, 0.017583, 0.0502, -0.14247, 0.18617, -0.14448, 0.066657, -0.016817, 0.0017805),
    4: (60.1234, -0.074267, 0.093361, -0.067006, 0.068385, -0.10288, 0.11076, -0.069465, 0.023313, -0.0032449),
    5: (2.7237, -0.033908, 0.029874, 0.21081, -0.85797, 1.8736, -2.4905, 1.9829, -0.86506, 0.15918),
    6: (-28.1724, -0.063461, -0.015614, 0.19107, -0.75238, 1.5827, -2.0089, 1.5283, -0.64412, 0.116),
    7: (-99.0, -0.081341, 0.04593, -0.0759, 0.075137, -0.046638, 0.0052489, 0.014885, -0.010356, 0.0022754),
    8: (-99.0, -0.12318, 0.098355, -0.16876, 0.23856, -0.2439, 0.16692, -0.071487, 0.017279, -0.0018008),
    9: (0.0, -0.11763, 0.083308, -0.099563, 0.096737, -0.065152, 0.02933, -0.00823, 0.0012938, -8.7255e-05),
    10: (-75.7666, -0.048204, 0.0016355, 0.0047023, -0.0086459, 0.005207, -0.0015284, 0.00020879, -5.7128e-06, -8.4875e-07),
    11: (-0.8032, 0.018105, -0.019108, 0.018349, -0.01173, 0.0046834, -0.0011102, 0.00015272, -1.1341e-05, 3.5362e-07),
    12: (-3.0447, -0.032924, 0.0090991, -0.00028884, 0.00011643, -8.8681e-05, 1.8501e-05, -1.8111e-06, 8.803e-08, -1.7254e-09),
    13: (98.0, 0.013434, -0.015067, 0.0065366, -0.0018045, 0.00031883, -3.5952e-05, 2.4859e-06, -9.5111e-08, 1.5296e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6283, None),  # 1
    (1.9349, 0.9175, 1.55),
    (8.8064, 0.1035, None),
    (11.2023, 0.3, 1.67),
    (4.2379, 0.372, None),  # 5
    (29.6129, 0.4062, 1.55),
    (-2411.5654, 0.3216, None),
    (-844.5684, 0.37, 1.67),
    (69.5992, 0.5194, None),
    (14.3111, 0.7969, 1.55),  # 10
    (-2.1975, 0.4704, None),
    (-1.35, 0.4992, 1.54),
    (-46.9527, 0.6312, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2968, None),  # 15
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
