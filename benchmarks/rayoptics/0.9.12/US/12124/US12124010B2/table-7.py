"""Wide-angle lens, 6 elements, 1.75 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.087  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0069, 0.41805, -0.58907, 0.86664, -1.0804, 1.0507, -0.77227, 0.42358, -0.17178, 0.050835, -0.010731, 0.0015531, -0.00014359, 7.3704e-06, -1.4721e-07),
    2: (-0.2057, 0.54245, -1.2295, 5.4459, -23.657, 78.113, -188.73, 333.26, -431.17, 407.28, -277.1, 132.0, -41.71, 7.8425, -0.66325),
    3: (-2.8977, 0.056733, -0.35847, 1.5136, -5.8797, 15.281, -25.356, 25.653, -14.222, 3.2535, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-47.2923, 0.09439, -0.024754, -0.032426, -1.0746, 16.647, -78.694, 180.1, -197.75, 78.571, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-12.8835, 0.011009, 0.38441, -7.8846, 81.174, -547.57, 2311.5, -5906.8, 8288.3, -4855.8, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.2289, -0.2495, 0.14121, 0.050466, -8.5724, 57.278, -196.86, 374.84, -378.3, 158.21, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (11.0328, -0.61562, 0.26925, 6.5968, -65.544, 310.7, -887.76, 1600.0, -1783.7, 1121.8, -303.1, 0.0, 0.0, 0.0, 0.0),
    9: (-0.7546, -0.57805, 0.21176, 5.8741, -31.422, 87.667, -154.72, 181.37, -141.34, 70.496, -20.381, 2.5972, 0.0, 0.0, 0.0),
    10: (-33.6715, -0.20028, -0.36586, 1.4346, 15.812, -115.58, 376.63, -764.77, 1063.3, -1047.7, 735.57, -361.36, 118.37, -23.266, 2.0773),
    11: (-1.0651, 0.30714, -1.1017, 3.125, -3.6489, -4.567, 24.104, -42.143, 42.304, -26.442, 10.181, -2.2143, 0.20825, 0.0, 0.0),
    12: (0.0841, -0.34921, -0.80743, 5.7584, -15.8, 26.941, -31.702, 26.775, -16.483, 7.4073, -2.4031, 0.54769, -0.083134, 0.0075406, -0.00030896),
    13: (-0.996, -1.2101, 2.1392, -2.9949, 3.1511, -2.4738, 1.4481, -0.63247, 0.20578, -0.049539, 0.0086877, -0.0010775, 8.9495e-05, -4.4628e-06, 1.0097e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.2904, 0.5304, 1.55),  # 1
    (11.6998, 0.5426, None),
    (2.8873, 0.4408, 1.62),
    (6.276, 0.2285, None),
    (0.0, -0.0141, None),  # 5
    (4.5643, 0.6235, 1.55),
    (-2.0928, 0.2568, None),
    (5.887, 0.27, 1.68),
    (2.1655, 0.1075, None),
    (138.9093, 1.0628, 1.54),  # 10
    (-0.7448, 0.0609, None),
    (2.2904, 0.4666, 1.65),
    (0.7386, 0.4851, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4954, None),  # 15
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
