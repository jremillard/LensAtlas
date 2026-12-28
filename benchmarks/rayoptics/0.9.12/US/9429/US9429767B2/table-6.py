"""US9429767B2/table-6: zoom lens, 10 elements, 4.1 to 19.6 mm, f/2.48 to 5.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.1, 2.48, 37.28, 13.701, 1.717, 1.5, 0.372133),
    2: (8.96, 3.96, 19.03, 6.683, 2.027, 8.208, 0.374539),
    3: (19.6, 5.75, 8.89, 0.245, 11.897, 4.777, 0.375364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.03276e-04, 3.39688e-05, -1.33401e-07, -7.65268e-09),
    2: (-0.0817, -9.89902e-04, 1.35186e-05, -1.53576e-08, 1.26747e-07),
    7: (0.0, 2.97886e-04, -2.58625e-05, 7.28337e-07, 1.01046e-07),
    8: (0.0, 5.64449e-05, -3.58157e-05, 2.73423e-06, -5.07294e-08),
    10: (-3.3293, 2.21688e-03, -8.40086e-05, 4.02543e-06, -1.18588e-07),
    11: (0.0, 6.61966e-04, -1.65326e-05, 1.1426e-06, -6.45036e-08),
    19: (0.0, -3.23608e-04, -8.26526e-05, 2.21271e-05, -1.04279e-06),
    20: (0.0, -9.14464e-05, -5.08511e-05, 1.59273e-05, -4.98904e-07),
    21: (0.0, 1.55851e-03, -4.71717e-04, 2.52328e-05, -1.36327e-06),
    22: (0.0, 2.08769e-03, -4.80051e-04, 2.06136e-05, -7.82542e-07),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1000.0, 0.4, (1.55332, 71.7)),  # 1
        (5.137, 1.9, None),
        (0.0, 4.0, (2.001, 29.1)),
        (0.0, 0.104, None),
        (-1000.0, 1.061, (1.94594, 18)),  # 5
        (-15.488, 0.239, None),
        (-9.704, 0.6, (1.88202, 37.2)),
        (-80.929, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.213, 1.801, (1.55332, 71.7)),  # 10
        (-14.818, 0.107, None),
        (10.73, 1.387, (1.497, 81.6)),
        (-60.78, 0.539, (1.91082, 35.3)),
        (5.019, 0.688, None),
        (8.705, 1.436, (1.59349, 67)),  # 15
        (-11.555, d16, None),
        (-14.117, 0.644, (1.92286, 20.9)),
        (-8.663, 0.662, None),
        (-10.626, 0.5, (1.80139, 45.5)),
        (18.283, d20, None),  # 20
        (438.675, 1.263, (1.54358, 55.7)),
        (-11.447, 0.87, None),
        (0.0, 4.6, (1.7725, 49.6)),
        (0.0, 0.2, None),
        (0.0, 0.21, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
