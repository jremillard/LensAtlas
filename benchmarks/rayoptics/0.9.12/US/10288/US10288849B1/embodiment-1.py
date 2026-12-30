"""Miniature camera lens, 7 elements, 3.772 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.71455

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.2762, -0.056763, -0.041114, -0.00041138, -0.11005, 0.27136, -0.29204, 0.12416),
    3: (-3.2179, -0.041089, -0.10274, -0.18261, 0.42117, -0.41577, 0.18901, -0.0093631),
    4: (-9.441, 0.13489, -0.060357, -0.052579, 0.29588, -0.13256, -0.22221, 0.18598),
    5: (101.79, 0.070315, -0.11245, 0.38601, -0.25837, 0.18646, -0.30727, 0.056082),
    6: (0.0, -0.035037, -0.22151, 0.45087, -0.69646, 0.45175, -0.092517, -0.10807),
    7: (0.0, -0.093498, 0.01115, -0.0888, 0.078782, 0.0043785, -0.11977, 0.12302),
    8: (-94.617, -0.12303, 0.004571, -0.013966, 0.029888, 0.018209, -0.028535, 0.012167),
    9: (6.5413, -0.094904, 0.0059642, 0.002387, 5.6561e-05, 0.0017002, -0.001212, 4.6145e-05),
    10: (0.4209, 0.012903, 0.022577, -0.0089564, -0.00022499, 0.00098587, 2.4579e-05, -0.00010566),
    11: (-2.8581, -0.071001, 0.032538, -0.000182, 9.3672e-05, -0.00010435, -1.7279e-05, 6.195e-06),
    12: (99.001, -0.0107, 0.0021705, -0.00033591, -0.0003638, 1.0953e-05, 4.682e-06, 7.2076e-07),
    13: (59.842, -0.0060187, -0.00023031, -0.00011249, -4.3373e-06, -1.4431e-07, -4.7747e-07, -2.0274e-07),
    14: (5.7936, -0.019311, 0.00063121, 0.00013, 5.3571e-06, -1.6165e-06, -6.1153e-07, -3.3729e-08),
    15: (-5.9679, -0.026308, 0.0037666, -0.00025413, -1.8977e-05, -1.3502e-07, 4.9508e-08, 1.8754e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5374, 0.076, 1.6713),  # 1
    (0.0, 0.133, 1.6713),  # 2: stop
    (1.2292, 0.067, None),
    (2.0883, 0.484, 1.5445),
    (-33.6773, 0.03, None),  # 5
    (2.8036, 0.27, 1.6713),
    (2.4601, 0.418, None),
    (9.7548, 0.437, 1.6713),
    (4.9046, 0.244, None),
    (-7.7419, 0.954, 1.5449),  # 10
    (-0.9942, 0.006, None),
    (-330.5143, 0.2, 1.713),
    (17.236, 0.216, None),
    (22.3971, 0.666, 1.5352),
    (1.1642, 0.515, None),  # 15
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 17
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
lens = build(ROWS, angle=38.76)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
