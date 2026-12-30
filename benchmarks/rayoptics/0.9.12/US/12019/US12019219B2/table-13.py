"""Wide-angle lens, 9 elements, 5.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-7.1123, 0.017464, -0.0072449, 0.0013839, -0.0015399, 0.00085544, -0.00025471),
    2: (-77.982, 0.0084791, -0.026056, 0.02057, -0.0083891, 0.0017804, -0.00029539),
    3: (-11.2456, 0.0025543, -0.01899, 0.021342, -0.0087196, 0.002575, -0.0004357),
    4: (10.9657, 0.0039471, -0.024587, 0.018619, -0.010977, 0.0058172, -0.001143),
    5: (-20.4657, -0.024343, 0.0029749, -0.011348, 0.0083233, -0.0013177, -0.00011591),
    6: (-6.8429, -0.023342, 0.018916, -0.016754, 0.010805, -0.0032733, 0.00035144),
    7: (-7.0519, -0.0073983, 0.0024475, -0.00070894, 0.00010635, -5.1062e-06, -2.5173e-06),
    8: (-90.0, -0.015932, 0.0018673, -0.0012385, 5.8781e-05, 6.9721e-05, -1.8275e-05),
    9: (-28.5129, -0.014565, -0.0038259, 0.0045686, -0.0024502, 0.00052022, -3.9132e-05),
    10: (90.0, -0.04628, 0.019266, -0.0099041, 0.0027209, -0.00043603, 3.4974e-05),
    11: (-1.3769, 0.042124, -0.017258, 0.0018908, 0.00034585, -9.5023e-05, 5.5112e-06),
    12: (-2.8273, 0.026217, -0.019871, 0.0073607, -0.0015677, 0.00018433, -8.855e-06),
    13: (-1.0017, -0.030702, 0.0036775, -0.00067449, 6.9597e-05, -1.0774e-05, 5.7977e-07),
    14: (-55.2531, 0.019232, -0.013792, 0.0036574, -0.00060332, 5.5219e-05, -2.0653e-06),
    15: (0.823, -0.0038944, -0.00011059, 0.00020732, -3.8551e-05, 3.1408e-06, -9.2446e-08),
    16: (-7.3358, 0.003481, -0.00037421, 0.0006313, -0.00018033, 1.7363e-05, -5.5902e-07),
    17: (36.396, -0.035141, -0.0026904, 0.0017356, -0.00024311, 1.6453e-05, -4.5991e-07),
    18: (-5.685, -0.020717, 0.0027319, -0.00021393, 9.8535e-06, -2.6376e-07, 3.0855e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3094, 0.3711, 1.54),  # 1
    (7.2072, 0.1, None),
    (8.0421, 0.2669, 1.54),
    (12.6984, 0.0684, None),
    (5.2123, 0.2, 1.64),  # 5
    (3.7867, 0.3753, None),
    (8.0577, 0.6733, 1.54),
    (22.058, 0.3527, None),
    (8.706, 0.6144, 1.54),
    (-41.2259, 0.1, None),  # 10
    (-3.2233, 0.2, 1.64),
    (-6.8795, 0.1954, None),
    (2.5971, 0.5353, 1.54),
    (8.0339, 0.567, None),
    (-6.5126, 0.3114, 1.54),  # 15
    (-2.6107, 0.7433, None),
    (-27.1905, 0.4, 1.54),
    (1.9363, 0.4256, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.3, None),  # 20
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
