"""Miniature camera lens, 7 elements, 6.63 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.22142

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4377, -0.00073211, -0.00013352, -0.00010398, 4.9259e-05, -2.1975e-05, 5.4622e-06, -8.6106e-07, 7.7171e-08, -2.8185e-09),
    2: (-43.5671, 0.034878, -0.041911, 0.023228, -0.0083607, 0.0020389, -0.00033275, 3.4654e-05, -2.0731e-06, 5.4058e-08),
    4: (-84.8456, 0.041845, -0.049434, 0.032823, -0.013737, 0.0037775, -0.00067717, 7.5958e-05, -4.8311e-06, 1.3246e-07),
    5: (-11.9696, 0.030535, -0.034461, 0.027145, -0.012514, 0.0033538, -0.00049014, 3.0089e-05, 5.7797e-07, -1.1546e-07),
    6: (-5.9456, 0.03105, -0.030229, 0.015679, -0.0054624, 0.00071408, 0.00022493, -0.00010129, 1.4539e-05, -7.4707e-07),
    7: (26.6596, 0.029715, -0.086667, 0.082624, -0.045475, 0.015972, -0.003587, 0.00048963, -3.6172e-05, 1.0697e-06),
    8: (4.1566, 0.030353, -0.082424, 0.08331, -0.046038, 0.015916, -0.0035051, 0.00046048, -3.0598e-05, 6.5216e-07),
    9: (-96.7599, 0.014942, -0.019621, 0.01216, -0.0066729, 0.0025941, -0.00061051, 7.3798e-05, -2.4293e-06, -1.7925e-07),
    10: (-94.2423, -0.041699, 0.022437, -0.0054222, -0.00075188, 0.0024718, -0.0016473, 0.00054456, -9.1999e-05, 6.3343e-06),
    11: (7.7866, -0.044699, 0.027559, -0.0076941, 0.002471, -0.00075753, 0.00044087, -0.00027866, 8.4238e-05, -1.0144e-05),
    12: (-49.3195, -0.022371, 0.0019316, -0.012685, 0.019415, -0.019199, 0.011806, -0.0044441, 0.0009334, -8.4868e-05),
    13: (-8.3109, -0.023732, -0.0015438, 0.0027626, -0.0051478, 0.0042603, -0.0020098, 0.00055576, -8.4252e-05, 5.4204e-06),
    14: (99.0, -0.096504, 0.028685, -0.008004, 0.0015277, 0.00012981, -0.00014715, 3.6699e-05, -4.3093e-06, 1.9988e-07),
    15: (-16.5448, -0.041784, 0.0068742, 0.00091348, -0.0015586, 0.00068939, -0.00016706, 2.371e-05, -1.8565e-06, 6.2507e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.222, 1.3851, 1.55),  # 1
    (4.87, 0.1551, None),
    (0.0, -0.0551, None),
    (6.18, 0.32, 1.64),
    (2.957, 0.1064, None),  # 5
    (2.136, 0.8395, 1.55),
    (12.3204, 0.025, None),
    (6.2716, 0.6487, 1.55),
    (7.732, 0.5403, None),
    (25.7839, 0.35, 1.67),  # 10
    (5.2132, 0.6168, None),
    (9.8709, 0.96, 1.64),
    (-17.7837, 0.7232, None),
    (200.0, 0.5625, 1.55),
    (3.3437, 0.1085, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5039, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=22.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
