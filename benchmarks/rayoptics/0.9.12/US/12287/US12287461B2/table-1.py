"""Miniature camera lens, 7 elements, 6.6 mm, f/1.23. RayOptics 0.9.12.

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
EPD = 5.23124

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.454, -0.0010652, -0.00053472, 0.00015233, -5.6814e-05, 7.892e-06, -2.5765e-07, -1.3599e-07, 2.4147e-08, -1.1629e-09),
    2: (-41.5989, 0.034831, -0.041889, 0.023232, -0.0083603, 0.0020389, -0.00033275, 3.4655e-05, -2.0731e-06, 5.4066e-08),
    4: (-96.5865, 0.047702, -0.048001, 0.028357, -0.010926, 0.0028241, -0.00048089, 5.1397e-05, -3.1099e-06, 8.0527e-08),
    5: (-9.8142, 0.017544, -0.002636, -0.0035358, 0.0038711, -0.0019959, 0.00059155, -9.9766e-05, 8.8188e-06, -3.1727e-07),
    6: (-5.2193, 0.0087149, 0.0049193, -0.011776, 0.0084465, -0.0037531, 0.0010745, -0.00018502, 1.726e-05, -6.7108e-07),
    7: (26.826, 0.029408, -0.076562, 0.066895, -0.034616, 0.011546, -0.0024867, 0.00032977, -2.4085e-05, 7.2282e-07),
    8: (3.9743, 0.042832, -0.078643, 0.062877, -0.02768, 0.0067377, -0.0006162, -0.00010416, 3.1834e-05, -2.322e-06),
    9: (-66.5019, 0.022017, -0.019564, 0.0020393, 0.0050577, -0.0045037, 0.0020278, -0.00052952, 7.5516e-05, -4.5222e-06),
    10: (-99.0, -0.026583, 0.0067376, -0.00066304, 0.0014116, 0.00011168, -0.00073354, 0.00034391, -6.615e-05, 4.7193e-06),
    11: (14.37, -0.034023, 0.01523, -0.0051362, 0.00938, -0.008486, 0.004893, -0.0018174, 0.00038038, -3.4625e-05),
    12: (-92.1637, -0.020637, -0.0041037, -0.008741, 0.017423, -0.018065, 0.011397, -0.0043574, 0.00091985, -8.2868e-05),
    13: (-71.6275, -0.019499, -0.0059024, 0.0052676, -0.0072675, 0.00587, -0.0027671, 0.00076817, -0.00011736, 7.6715e-06),
    14: (-99.0, -0.15982, 0.077301, -0.029713, 0.0025968, 0.0039226, -0.0020406, 0.00045955, -5.0895e-05, 2.2482e-06),
    15: (-29.1248, -0.080454, 0.028642, -0.0071172, -0.00092039, 0.0014353, -0.00049194, 8.4269e-05, -7.463e-06, 2.7418e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2217, 1.4, 1.55),  # 1
    (5.5364, 0.1496, None),
    (0.0, -0.0496, None),
    (7.3276, 0.32, 1.64),
    (2.9685, 0.1509, None),  # 5
    (2.1437, 1.1692, 1.55),
    (12.5406, 0.025, None),
    (6.2918, 0.582, 1.55),
    (7.5818, 0.5315, None),
    (102.6062, 0.35, 1.67),  # 10
    (6.9322, 0.4627, None),
    (9.9717, 0.9583, 1.64),
    (-20.694, 0.8339, None),
    (-57.9171, 0.3, 1.55),
    (3.3267, 0.1057, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5009, None),  # 17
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
lens = build(ROWS, angle=22.8)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
