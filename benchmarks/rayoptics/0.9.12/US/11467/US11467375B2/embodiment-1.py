"""Miniature camera lens, 7 elements, 4.925 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.6533, -0.0051316, -0.0031938, -0.00060935, 0.00099028, -0.00073589, 0.00019009, -2.4179e-05),
    2: (-40.767, -0.031892, 0.036678, -0.019328, 0.0055828, -0.0013738, 0.00036514, -4.8173e-05),
    3: (2.2155, -0.07345, 0.058697, -0.032253, 0.011666, -0.0043708, 0.0013983, -0.00016461),
    4: (3.7363, -0.003617, -0.033403, 0.069243, -0.098475, 0.075052, -0.031323, 0.005351),
    5: (242.14, -0.070319, 0.067301, -0.15923, 0.17898, -0.11671, 0.038419, -0.0040598),
    6: (-164.24, -0.059292, 0.1022, -0.1975, 0.18155, -0.09932, 0.03199, -0.0043265),
    7: (-35.52, -0.059755, 0.093624, -0.11317, 0.067436, -0.018819, 0.0022673, -6.7963e-05),
    8: (20.699, -0.067235, 0.039142, -0.030434, 0.011264, 0.0006097, -0.0015686, 0.00029936),
    9: (-255.48, -0.016053, -0.012912, 0.039181, -0.042068, 0.018804, -0.0039145, 0.00031549),
    10: (-56.681, -0.10714, 0.055175, 0.01521, -0.032562, 0.014381, -0.0026898, 0.00018702),
    11: (-10.104, 0.022388, -0.10515, 0.090302, -0.041266, 0.0098108, -0.001159, 5.5036e-05),
    12: (-437.98, 0.079833, -0.12749, 0.075811, -0.025284, 0.0047348, -0.00045796, 1.7781e-05),
    13: (-28.177, -0.15058, 0.047543, -0.0050447, -0.00018111, 8.6984e-05, -7.0414e-06, 1.8339e-07),
    14: (-6.2696, -0.085115, 0.034777, -0.0082939, 0.0011671, -9.6559e-05, 4.3987e-06, -8.6453e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.421, 0.779, 1.7251),  # 1
    (4.028, 0.03, None),
    (3.18, 0.316, 2.0892),
    (2.99, 0.607, None),
    (27.701, 0.344, 1.6667),  # 5
    (7.459, 0.062, None),
    (13.418, 0.679, 1.5462),
    (-16.735, 0.308, None),
    (4.589, 0.352, 1.6407),
    (2.602, 0.065, None),  # 10
    (2.372, 0.438, 1.5462),
    (7.321, 0.215, None),
    (2.264, 0.792, 1.5363),
    (1.698, 0.535, None),
    (0.0, 0.21, 1.5183),  # 15
    (0.0, 0.568, None),  # 16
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
