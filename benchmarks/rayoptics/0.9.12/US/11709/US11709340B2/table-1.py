"""Wide-angle lens, 7 elements, 3.13 mm, f/1.52. RayOptics 0.9.12.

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
EPD = 2.03814

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.13784, -0.11807, 0.24839, -0.3809, 0.39768, -0.27608, 0.121, -0.030235, 0.0032503),
    2: (0.0, 0.14536, -0.1112, 0.64216, -1.8928, 3.406, -3.7852, 2.5359, -0.93525, 0.14453),
    3: (0.0, -0.092298, 0.15528, -0.18555, -0.11523, 0.83733, -1.4182, 1.2163, -0.53924, 0.097983),
    4: (0.0, -0.14394, 0.090477, -0.3796, 1.403, -3.0727, 3.801, -2.46, 0.65429, 0.0),
    6: (0.0, -0.056335, 0.046881, -0.42785, 1.3777, -2.9415, 3.9886, -3.255, 1.4495, -0.26198),
    7: (0.0, -0.032042, -0.32168, 1.489, -4.9071, 10.035, -12.895, 10.184, -4.5278, 0.87075),
    8: (0.0, -0.27205, 0.33818, -1.0747, 3.7775, -8.4799, 12.151, -10.564, 4.9931, -0.97754),
    9: (0.0, 0.12399, -1.5034, 3.7075, -5.7197, 6.3546, -4.9347, 2.5067, -0.75306, 0.10306),
    10: (0.0, 0.60021, -1.972, 3.8487, -5.3678, 5.3791, -3.7964, 1.7828, -0.49741, 0.061997),
    11: (0.0, 0.088369, 0.018544, 0.027867, -0.46175, 0.81046, -0.68521, 0.31963, -0.078466, 0.0078947),
    12: (-1.0, -0.042637, -0.1694, 0.11849, 0.0069258, -0.080635, 0.061251, -0.021452, 0.0037257, -0.00025932),
    13: (-1.0, 0.05047, -0.30924, 0.32696, -0.21651, 0.090293, -0.022974, 0.0034235, -0.00027195, 8.7866e-06),
    14: (-1.0, -0.47049, 0.21142, -0.089232, 0.049128, -0.019805, 0.0047809, -0.00067142, 5.1119e-05, -1.6399e-06),
    15: (-1.0, -0.53315, 0.38414, -0.22965, 0.099818, -0.028897, 0.0053362, -0.00060084, 3.751e-05, -9.9405e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7.2343, 0.2562, 1.68),  # 1
    (-8.4822, 0.03, None),
    (1.6116, 0.4968, 1.55),
    (2.3706, 0.146, None),
    (0.0, 0.1379, None),  # 5
    (3.9282, 0.5026, 1.55),
    (-6.5171, 0.4586, None),
    (-1.7875, 0.22, 1.68),
    (-4.4126, 0.03, None),
    (-7.4678, 0.4769, 1.55),  # 10
    (-2.2511, 0.03, None),
    (1.56, 0.3228, 1.67),
    (1.9346, 0.4813, None),
    (1.7772, 0.3021, 1.54),
    (1.0382, 0.539, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2097, None),  # 17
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
lens = build(ROWS, angle=45.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
