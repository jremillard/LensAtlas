"""Telephoto lens, 6 elements, 15.36 mm. RayOptics 0.9.12.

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
EPD = 3.87748

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0791, -0.00043807, -0.000439, 0.0005433, -0.0004, 0.000179, -5e-05, 8.36e-06, -7.8e-07, 3.0453e-08),
    3: (-99.0, 0.00046226, -0.003436, 0.0044073, -0.00237, 0.000473, 6.61e-05, -4.3e-05, 5.65e-06, -1.6509e-07),
    4: (-75.0965, 0.0043118, -0.005453, -0.00561, 0.020978, -0.02258, 0.012281, -0.00365, 0.000562, -3.5086e-05),
    5: (37.5651, -0.0075447, 0.029484, -0.060557, 0.091772, -0.08887, 0.051923, -0.01762, 0.003191, -0.00023817),
    6: (20.224, 0.0051427, 0.055145, -0.078001, 0.067247, -0.04723, 0.026513, -0.0099, 0.002049, -0.00017507),
    7: (-0.7549, 0.0055074, 0.074528, -0.11603, 0.12107, -0.1062, 0.071072, -0.0303, 0.007041, -0.00067307),
    8: (-0.074, -0.024552, 0.060167, -0.11643, 0.16715, -0.16578, 0.106, -0.04082, 0.008543, -0.00074329),
    9: (-0.1, -0.014486, 0.01272, -0.039483, 0.070283, -0.07399, 0.04719, -0.01777, 0.003616, -0.00030518),
    10: (12.8915, 0.0039202, -0.012126, -0.001594, 0.011403, -0.01737, 0.013951, -0.0062, 0.001419, -0.00012828),
    11: (0.63, -0.0060639, -0.001098, 0.0016815, -0.00964, 0.007614, -0.00143, -0.00075, 0.000368, -4.4353e-05),
    12: (-15.8883, -0.15155, 0.078091, -0.010599, -0.03853, 0.042218, -0.02061, 0.005063, -0.00054, 9.437e-06),
    13: (-0.1509, -0.15136, 0.091076, -0.045318, 0.011596, 0.002677, -0.00343, 0.001218, -0.0002, 1.29e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.9764, 0.6216, 1.55),  # 1
    (0.0, 1.6784, 1.55),  # 2: stop
    (202.5237, 0.2633, None),
    (29.1344, 0.35, 1.55),
    (28.9435, 0.1273, None),  # 5
    (-23.4619, 0.2141, 1.65),
    (5.8221, 0.09, None),
    (3.5297, 0.479, 1.55),
    (4.9473, 2.7815, None),
    (-8.7763, 0.4715, 1.67),  # 10
    (-4.6145, 0.1227, None),
    (10.7625, 0.28, 1.55),
    (3.5315, 2.7611, None),
    (0.0, 0.2, 1.52),
    (0.0, 3.1496, None),  # 15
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
lens = build(ROWS, angle=10.06)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
