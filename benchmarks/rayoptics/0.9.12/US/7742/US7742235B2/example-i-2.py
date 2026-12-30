"""Zoom lens, 6 elements, 4.7501 to 16.6225 mm, f/2.91852 to 6.20607. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.62757, 12.9102, 2.7747, 3.9251, 0.893289),
    2: (2.19462, 5.3058, 8.9448, 3.1862, 0.867001),
    3: (2.67843, 1.356, 19.0009, 1.101, 0.909834),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.62102, 0.000992546, -1.40756e-05, 4.25996e-07, 1.33195e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 0.000102754, -5.88457e-06, 9.71502e-08, 2.50977e-08, -1.28748e-09, 2.2678e-11),
    6: (-0.216239, -0.000293181, 1.76984e-06, -6.38403e-07, 2.37553e-09, 0.0, 0.0),
    11: (0.0, 0.000515062, -1.07227e-05, 5.16505e-07, 0.0, 0.0, 0.0),
    12: (0.0, 0.000965716, -3.51255e-05, 1.27827e-06, -1.52609e-08, -1.44118e-12, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (53.39832, 1.0, 1.90366),  # 1
        (4.97707, 1.5133, None),
        (9.90846, 1.6, 2.14),
        (25.65453, d4, None),
        (0.0, 0.35, None),  # 5
        (4.58435, 2.5, 1.883),
        (-126.19984, 0.4, 1.84032),
        (3.80605, 0.4769, None),
        (13.15784, 1.1441, 1.54422),
        (-11.70916, d10, None),  # 10
        (11.95744, 1.52, 1.68863),
        (-269.00643, d12, None),
        (0.0, 0.78, 1.5168),
        (0.0, d14, None),  # 14
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.194)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
