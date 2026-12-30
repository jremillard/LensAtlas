"""Wide-angle lens, 5 elements, 2.75 mm, f/2. RayOptics 0.9.12.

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
EPD = 1.3673

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.6663, 0.065474, -0.042246, 0.037893, -0.040535, 0.024446, -0.0073105, 0.00019175, 0.0, 0.0),
    2: (-3.6045, 0.11934, -0.078578, 0.081435, -0.25424, 0.31562, -0.36085, 0.15183, 0.0, 0.0),
    4: (0.0, -0.10058, -1.3747, 22.022, -208.6, 1174.5, -4038.0, 8306.6, -9390.6, 4486.0),
    5: (1.2365, -0.089777, 0.18074, -0.38587, 0.52925, -0.13622, -0.91911, 1.6501, -1.1693, 0.31178),
    6: (-90.0, -0.084066, 0.21878, -0.46649, 0.73644, -0.8853, 0.73092, -0.37227, 0.10483, -0.012545),
    7: (5.593, -0.037483, 0.041, -0.12455, 0.16945, -0.23328, 0.242, -0.1462, 0.046393, -0.0060219),
    8: (0.1061, -0.015208, 0.58218, -1.4422, 2.4991, -3.1219, 2.5768, -1.2912, 0.35391, -0.040747),
    9: (-14.6857, -0.54274, 1.5964, -3.0277, 4.3068, -4.3655, 2.9813, -1.2897, 0.31959, -0.034704),
    10: (-9.5809, -0.26056, 0.39709, -0.53498, 0.51849, -0.34766, 0.15405, -0.042477, 0.006612, -0.00044792),
    11: (-0.6405, -0.30023, 0.22866, -0.17347, 0.10055, -0.042002, 0.011948, -0.0021768, 0.00022769, -1.0389e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.2556, 0.4962, 1.64),  # 1
    (1.5217, 0.4921, None),
    (0.0, 0.1, None),
    (-5.1686, 0.8103, 1.76),
    (-1.856, 0.1, None),  # 5
    (15.3674, 0.74, 1.64),
    (-4.1171, 0.4925, None),
    (-1.7725, 0.4, 1.64),
    (-3.605, 0.2397, None),
    (1.4391, 0.8446, 1.64),  # 10
    (1.3708, 0.4697, None),
    (0.0, 0.21, 1.51),
    (0.0, 0.459388, None),  # 13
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
lens = build(ROWS, angle=53.63)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
