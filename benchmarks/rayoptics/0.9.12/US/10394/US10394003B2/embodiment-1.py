"""Miniature camera lens, 7 elements, 4.258 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 2.129

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.099038, -0.006514078, 0.003251111, -0.005830048, 3.23e-05, -0.000101599, -8.81e-05, 2.53e-05),
    3: (0.3116, 0.045454893, -0.1904935, 0.21317882, -0.11356868, 0.019150876, 0.006175913, -0.002306476),
    4: (-9.5197, 0.068745603, -0.27129038, 0.31207335, -0.16151104, 0.035450424, 0.001723808, -0.001802148),
    5: (1.294268, 0.059037227, -0.19734298, 0.14465985, -0.043692724, 0.000590294, -0.000486497, 0.000465772),
    6: (4.789226, 0.056347368, -0.10141268, 0.043841061, -0.015341056, -9.57e-05, 0.001056949, -0.000144986),
    7: (-5297.164, 0.001228973, 0.019462326, 0.020936072, -0.042172326, 0.009974187, 0.0054683, -0.002847182),
    8: (21.53665, -0.053246348, 0.023169965, 0.001551422, -0.003425878, -0.005043537, 0.001571644, 0.000952688),
    9: (2821.371, -0.094750144, 0.024431358, -0.004969066, 0.000954236, -0.000314192, -0.001925982, 0.002093489),
    10: (3.89262, -0.052652546, 0.002326726, -0.007562298, -0.001081351, -0.000136631, 9.47e-05, -7.69e-05),
    11: (18.67242, -0.007259112, -0.006850966, 0.001464134, -0.00049712, 7.34e-05, -2.01e-06, -3.2e-06),
    12: (-0.94944, -0.063436852, 0.005270658, -0.00029042, 6.57e-05, -1.74e-06, 4.3e-07, -2.91e-07),
    13: (0.88917, -0.017993888, -0.007269388, 0.001697227, -0.000212856, 1.24e-05, 1.44e-07, -4.07e-08),
    14: (-3007000.0, -0.098553735, 0.020894359, -0.00145987, -2.53e-06, 1.95e-06, 2.59e-08, 9.05e-09),
    15: (-30.334, -0.068617633, 0.011337514, -0.000967107, 3.67e-05, 4.19e-06, -7.18e-07, 2.74e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.982, 0.271, 1.7098),  # 1
    (0.0, 0.236, 1.7098),  # 2: stop
    (4.315, 0.063, None),
    (5.588, 0.287, 1.6355),
    (2.511, 0.06, None),  # 5
    (3.261, 0.509, 1.5346),
    (22.265, 0.3, None),
    (-6.08, 0.285, 1.7197),
    (111.844, 0.046, None),
    (5.0, 0.428, 1.6508),  # 10
    (10.274, 0.225, None),
    (2.251, 0.662, 1.5346),
    (4.046, 0.766, None),
    (-856.5687, 0.387, 1.6355),
    (4.506203, 0.264, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.262, None),  # 17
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
lens = build(ROWS, angle=40.26)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
