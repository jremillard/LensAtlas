"""Wide-angle lens, 6 elements, 2.11 mm, f/2.48. RayOptics 0.9.12.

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
EPD = 0.83134

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (46.1516, 0.03611, -0.012315, 0.0031387, -0.00053966, 5.6862e-05, -3.3147e-06, 8.2021e-08),
    2: (-0.2492, 0.066864, -0.00094516, 0.0067756, -0.021705, 0.025517, -0.011314, 0.0015572),
    3: (1.7564, -0.019975, -0.018568, 0.036218, -0.056964, 0.04591, -0.020065, 0.0038054),
    4: (80.0, -0.051531, -0.052052, 0.58662, -1.9086, 3.2361, -2.7359, 0.9198),
    6: (1.3132, -0.057759, 0.032832, 0.11044, -0.49721, 0.82796, -0.62393, 0.18739),
    7: (-19.7462, -0.16889, -0.12533, 0.82553, -2.3324, 3.6433, -2.8512, 0.90537),
    8: (-51.7327, -0.30909, -0.052315, 0.56031, -1.4056, 2.0667, -1.4874, 0.41403),
    9: (-53.8462, 0.017988, -0.42907, 1.0901, -1.4867, 1.212, -0.53139, 0.094683),
    10: (-37.2614, 0.039639, -0.26837, 0.43378, -0.40367, 0.18756, -0.018014, -0.0081989),
    11: (-0.2164, 0.0036712, -0.0175, 0.028532, -0.02274, -0.00025228, 0.0097286, -0.0030324),
    12: (70.0, -0.12147, 0.023649, 0.013654, -0.01607, 0.00925, -0.0025543, 0.00026323),
    13: (-3.3264, -0.1096, 0.058028, -0.026274, 0.0085179, -0.0017989, 0.00021325, -1.0735e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-29.8474, 0.7678, 1.54),  # 1
    (1.7204, 1.3253, None),
    (6.6514, 1.4054, 1.67),
    (74.4729, 0.1951, None),
    (0.0, -0.0906, None),  # 5
    (1.9811, 0.8113, 1.55),
    (-4.557, 0.1532, None),
    (-7.684, 0.38, 1.67),
    (2.9209, 0.0453, None),
    (2.8259, 0.8741, 1.55),  # 10
    (-1.9644, 0.7913, None),
    (-175.8274, 0.8198, 1.54),
    (2.0339, 0.4118, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 15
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
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
