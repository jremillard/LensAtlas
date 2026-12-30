"""Wide-angle lens, 4 elements, 1.51 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.023757, -0.0072283, 0.001382, -0.00016669, 1.2338e-05, -5.0722e-07, 8.8125e-09),
    2: (-0.7475, 0.025422, 0.087594, -0.1632, 0.14784, -0.075523, 0.020181, -0.0021608),
    3: (-43.611, -0.037117, 0.01113, -0.064491, 0.12129, -0.10089, 0.041578, -0.0068791),
    4: (0.0, -0.029738, -0.053272, 0.64035, -2.1272, 3.5357, -2.8668, 0.9116),
    6: (10.7649, -0.055391, 0.028572, -0.035312, 0.027512, -0.012867, 0.0044917, -0.00078006),
    7: (-0.0069, -0.10383, 0.033561, 0.024952, -0.055329, 0.03931, -0.013183, 0.0017516),
    8: (-0.4098, -0.099204, 0.048038, -0.02624, 0.0090335, -0.0019715, 0.00024638, -1.3575e-05),
    9: (-1.2053, 0.050984, -0.019611, 0.0048247, -0.0014225, 0.00034463, -4.6596e-05, 2.5287e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1068.439, 0.8106, 1.53),  # 1
    (1.4792, 1.2393, None),
    (11.0136, 0.7533, 1.62),
    (45.6866, 0.1107, None),
    (0.0, 0.3494, None),  # 5
    (5.6161, 1.4764, 1.53),
    (-2.8804, 0.4712, None),
    (1.8061, 2.0, 1.53),
    (7.6725, 0.6995, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.401, None),  # 11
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
