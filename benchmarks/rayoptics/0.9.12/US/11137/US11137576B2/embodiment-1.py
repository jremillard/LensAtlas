"""Wide-angle lens, 8 elements, 1.32 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.733333

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-12.701, 0.17908, -0.11544, 0.054239, -0.015813, 0.0026119, -0.0001799, 0.0),
    2: (17.624, 0.097363, 0.55692, -1.0787, 0.99959, -0.46322, 0.086843, 0.0),
    3: (-3.4765, -0.18447, 1.1999, -2.4851, 2.8668, -1.7181, 0.40162, 0.0),
    4: (-11.01, 0.24205, 0.54685, -1.7353, 3.5037, -1.4665, 0.28336, 0.0),
    6: (11.722, -0.15448, 0.038042, -4.0552, 13.043, -30.901, 0.0, 0.0),
    7: (-83.672, -1.3364, 4.3992, -17.979, 40.853, -43.794, 0.0, 0.0),
    8: (90.0, -0.38069, -0.83906, 2.3329, -5.7435, 12.202, -8.2589, 0.0),
    9: (-1.0398, 0.19961, -2.7223, 11.085, -27.227, 31.613, -13.26, 0.0),
    10: (-2.8846, -0.29211, 1.2726, 2.7402, -21.871, 43.372, -40.677, 15.652),
    11: (-0.97583, 0.61633, -0.19001, 1.2288, -3.6564, 3.988, -1.866, 0.3123),
    12: (-9.1911, 0.1659, -0.59776, 1.0347, -1.1771, 0.70834, -0.20439, 0.022453),
    13: (-0.77191, 0.15556, -1.9203, 3.3479, -2.823, 1.2494, -0.27728, 0.024303),
    14: (-22.984, 0.86346, -3.176, 4.4589, -3.2367, 1.2724, -0.25653, 0.020767),
    15: (-90.0, 0.32018, -0.27506, -0.049454, 0.19316, -0.11664, 0.029349, -0.0027058),
    16: (-5.057, -0.19054, 0.15336, -0.11769, 0.07364, -0.030249, 0.0065013, -0.00054176),
    17: (-3.1464, -0.20561, 0.057775, -0.017788, 0.020568, -0.010568, 0.0022048, -0.00016456),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.755, 0.361, 1.525),  # 1
    (6.634, 0.167, None),
    (1.574, 0.475, 1.639),
    (2.506, 0.419, None),
    (0.0, -0.001, None),  # 5
    (2.775, 0.379, 1.544),
    (-2.13, 0.14, None),
    (11.544, 0.573, 1.544),
    (-1.037, 0.135, None),
    (-0.365, 0.224, 1.669),  # 10
    (-0.734, 0.01, None),
    (0.826, 0.369, 1.544),
    (1.385, 0.064, None),
    (1.099, 0.188, 1.544),
    (2.022, 0.033, None),  # 15
    (0.776, 0.204, 1.525),
    (0.64, 0.35, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.199, None),  # 19
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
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
radius, thickness, index = ROWS[15]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[16][0], 0.0, None)], first=16))
lens = build(ROWS, angle=60.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
