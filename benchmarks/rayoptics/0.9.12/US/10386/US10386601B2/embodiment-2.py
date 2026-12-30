"""Miniature camera lens, 6 elements, 3.851 mm, f/2. RayOptics 0.9.12.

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
EPD = 1.9255

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.41347, -0.016841126, 9.60961e-05, -0.016042327, 0.013397526, -0.009497203, 0.002412159, -0.00201),
    3: (0.39516, -0.025939561, -0.007457301, -0.007816363, -0.007614095, -0.012872668, 0.007580946, -0.004418155),
    4: (-9.459, 0.025032831, -0.04050077, -0.006891237, 0.034979167, -0.073825378, 0.026083334, -0.003447511),
    5: (14.094, -0.049540561, -0.028660158, -0.042255928, 0.052685402, -0.07062186, 0.028510778, 7.22e-05),
    6: (-29564000.0, -0.090737102, -0.057543365, -0.069865312, -0.009879505, 0.030698881, 0.006020615, -0.001462454),
    7: (-4700500.0, -0.056816425, 0.034843644, -0.14190905, 0.15303052, -0.085228458, 0.020806396, -0.000747606),
    8: (2.9693, -0.053995049, 0.033280304, 0.080607396, -0.052211236, -0.011156695, 0.019739336, -0.00447),
    9: (-0.23263, 0.000112507, -0.036976223, 0.060158311, -0.038209945, 0.017332591, -0.002805499, 0.000126),
    10: (-6.121, 0.06050339, -0.20692314, 0.35557283, -0.42925139, 0.30413033, -0.111, 0.016009073),
    11: (-12.497, -0.14456797, 0.23971129, -0.25598814, 0.17064027, -0.063953572, 0.012363335, -0.00097),
    12: (-11.401, -0.14456797, 0.028331241, -0.001962014, -0.000252612, 1.37428e-05, 7.2579e-06, -7.19e-07),
    13: (-10.782, -0.10339561, 0.017223227, -0.003005228, 0.000328, -1.81e-05, 3.29e-07, -5.56e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.823, 0.233, 1.535),  # 1
    (0.0, 0.139, 1.535),  # 2: stop
    (2.281, 0.13, None),
    (2.828, 0.489, 1.514),
    (9.877, 0.303, None),  # 5
    (-182.78, 0.248, 1.6019),
    (-181.105, 0.283, None),
    (-2.75, 0.442, 2.128123),
    (-1.726, 0.049, None),
    (-1.337, 0.253, 1.614),  # 10
    (-4.769, 0.276, None),
    (1.86, 0.664, 2.097087),
    (1.943183, 0.856, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.832, None),  # 15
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
lens = build(ROWS, angle=42.365)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
