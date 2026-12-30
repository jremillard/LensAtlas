"""Zoom lens, 11 elements, 3.9875 to 18.122 mm, f/2.60838 to 5.4593. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d2, d8, d19, d21
    1: (1.52873, 0.2508, 23.2415, 4.3874, 3.589457),
    2: (2.3198, 1.7775, 8.3095, 8.895, 4.49887),
    3: (3.31947, 4.8058, 0.5008, 20.3693, 5.578348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (4.81915, -0.000152082, 2.33654e-06, 5.39756e-08, -9.02184e-10),
    6: (0.0, -0.000371267, -2.17506e-06, 1.96115e-07, -3.69473e-09),
    11: (0.0, -0.000224963, 1.95144e-06, -1.85152e-06, 1.15426e-07),
    16: (0.0, 0.00366678, -7.67127e-05, -2.55219e-06, 1.02005e-07),
    17: (0.0, 0.00336746, -9.35689e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (33.078, 3.361, 1.88467),  # 1
        (187.678, d2, None),
        (243.888, 0.4, 1.86731),
        (8.611, 3.116, None),
        (33.441, 0.5, 1.69384),  # 5
        (8.225, 2.693, None),
        (13.744, 1.386, 1.96213),
        (28.069, d8, None),
        (7.598, 1.56, 1.88723),
        (96.352, 0.15, None),  # 10
        (7.916, 2.04, 1.772),
        (-15.524, 0.008, 1.56732),
        (-15.524, 0.3, 1.92748),
        (4.666, 1.333, None),
        (0.0, 1.975, None),  # 15
        (-5.46, 0.4, 1.53704),
        (-7.881, 0.1, None),
        (19.662, 1.366, 1.48716),
        (-9.922, d19, None),
        (11.183, 1.793, 1.50177),  # 20
        (133.123, d21, None),  # 21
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
lens = build(table, epd=epd, angle=46.1998)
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
