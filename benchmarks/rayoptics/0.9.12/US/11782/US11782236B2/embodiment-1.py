"""Wide-angle lens, 6 elements, 3.513 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.01897

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (88.632, 0.10143, -0.048394, 0.055648, -0.053165, 0.03452, -0.014233, 0.0035874, -0.00050896, 3.087e-05),
    3: (-166.25, 0.10692, 0.057065, -0.24528, 0.51389, -0.64776, 0.51417, -0.2492, 0.067586, -0.0078919),
    5: (-1.4265, 0.06729, -0.24905, 1.0595, -2.7213, 4.4265, -4.5705, 2.8925, -1.0184, 0.15101),
    6: (99.0, 0.0031763, -0.18755, 1.0285, -3.2509, 6.2038, -7.3051, 5.1803, -2.0269, 0.33487),
    7: (54.06, -0.031603, 0.16008, -0.93719, 2.335, -3.169, 2.0888, -0.21297, -0.49945, 0.19908),
    8: (3.1889, 0.076102, -0.49868, 0.40311, 0.062529, 0.22556, -1.2071, 1.3909, -0.67898, 0.12549),
    9: (30.666, -0.12814, 0.33772, -2.6598, 6.6785, -8.6944, 6.4774, -2.7508, 0.61532, -0.056168),
    10: (-88.54, -0.10289, 0.27691, -0.90678, 1.4257, -1.3174, 0.76081, -0.26795, 0.052356, -0.0043328),
    11: (31.176, -0.090721, 0.2614, -0.52954, 0.47007, -0.18902, 0.024444, 0.0059691, -0.002267, 0.00020689),
    12: (-3.2972, -0.064964, -0.027145, 0.087745, -0.097667, 0.059825, -0.020324, 0.0038441, -0.00038107, 1.5478e-05),
    13: (-40.058, -0.028455, -0.045141, 0.041655, -0.017726, 0.0044041, -0.00066158, 5.8991e-05, -2.8707e-06, 5.8635e-08),
    14: (-4.4183, -0.047365, 0.013171, -0.0021766, 0.00011851, 2.1573e-05, -4.9368e-06, 4.3344e-07, -1.8387e-08, 3.0755e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.111, None),  # 1
    (-17.279, 0.248, 1.5444),
    (50.226, 0.863, None),
    (0.0, -0.182, None),  # 4: stop
    (2.406, 0.565, 1.5444),  # 5
    (-20925.533, 0.511, None),
    (-10.146, 0.496, 1.5444),
    (-3.406, 0.046, None),
    (-9.149, 0.407, 1.661),
    (6.535, 0.144, None),  # 10
    (-10.251, 1.313, 1.5444),
    (-0.936, 0.182, None),
    (15.939, 0.577, 1.5385),
    (0.943, 0.71, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.477, None),  # 16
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
lens = build(ROWS, angle=48.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
