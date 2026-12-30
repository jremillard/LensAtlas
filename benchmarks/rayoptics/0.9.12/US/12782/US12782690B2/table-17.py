"""Wide-angle lens, 7 elements, 1.689 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    4: (-0.90236, -0.048356, 0.0088355, -0.082786, 0.070825, -0.033328, 0.011412, -0.0030959, 0.00063968, -9.1477e-05, 7.927e-06, -2.9918e-07, -5.7734e-09, 6.2472e-10, 2.1842e-13),
    5: (-4.4021, 1.5101, -4.5369, 12.392, -27.171, 44.493, -53.657, 47.652, -31.15, 14.888, -5.116, 1.2239, -0.19207, 0.017591, -0.00070091),
    6: (4.9585, 0.030159, 0.30854, -1.7882, 7.1284, -19.368, 37.201, -51.528, 51.914, -37.998, 19.96, -7.3191, 1.776, -0.25587, 0.016545),
    7: (42.309, 0.072762, -0.097795, 0.5353, -0.79249, -2.0353, 12.641, -28.32, 35.379, -25.906, 10.404, -1.7721, 0.00040114, 0.0003493, 8.2516e-05),
    10: (-2.8565, 0.005273, -0.0050797, 0.0044535, -0.0024717, 0.00077976, -9.2075e-05, -1.7138e-05, 6.0471e-06, -4.7476e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-80.101, -0.18431, 0.011765, 0.1218, -0.1087, 0.046789, -0.011543, 0.0016396, -0.00012204, 3.5518e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-57.855, -0.20331, 0.063561, 0.075849, -0.085389, 0.039654, -0.010342, 0.0015658, -0.00012741, 4.2516e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-22.855, -0.081076, 0.09346, -0.063756, 0.030853, -0.010356, 0.0022913, -0.00031575, 2.4472e-05, -8.1169e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-5.3912, -0.0041207, 0.013107, -0.010014, 0.0041362, -0.0010779, 0.00018734, -2.1489e-05, 1.454e-06, -4.2535e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-35.545, 0.033671, -0.011055, 0.0073478, -0.0047958, 0.0017243, -0.00034265, 3.7944e-05, -2.1963e-06, 5.2483e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -4.44, None),  # 1
    (8.161, 0.684, 1.661),
    (2.858, 0.748, None),
    (0.99, 0.489, 1.5346),
    (0.616, 0.964, None),  # 5
    (3.954, 0.908, 1.6613),
    (7.38, 0.875, None),
    (-20.138, 1.302, 1.5928),
    (-1.984, 0.05, None),
    (3.876, 1.756, 1.5444),  # 10
    (-3.502, 0.03, None),
    (-3.898, 0.506, 1.661),
    (2.754, 0.351, None),
    (1.678, 1.337, 1.5444),
    (-9.927, 0.337, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.466, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
