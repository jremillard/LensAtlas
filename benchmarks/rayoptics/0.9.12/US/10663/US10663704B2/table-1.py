"""Zoom lens, 12 elements, 18.4 to 52 mm, f/3.66 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (4.6, 0.79731, 4.43546, 15.72774, 14.76587),
    2: (7.99991, 5.94803, 4.0617, 6.29491, 24.109008),
    3: (12.9999, 26.60122, 5.95917, 2.048, 26.720597),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (84.1749, -7.49845e-05, -1.69086e-08, -1.81387e-09, 7.35712e-11),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (43.8295, 1.2, 1.84666),  # 1
        (31.763, 10.0, 1.755),
        (109.2239, d3, None),
        (50.1616, 1.2, 1.90366),
        (12.0806, 6.8, None),  # 5
        (-100.4932, 1.2, 1.8042),
        (32.0847, 0.5, None),
        (22.5028, 4.0, 1.92286),
        (10044.2545, d9, None),
        (-38.446, 1.0, 1.8061),  # 10
        (-83.2624, d11, None),
        (-116.2034, 1.0, 1.8042),
        (-45.1463, 1.2, None),
        (14.8637, 4.0, 1.744),
        (-18.7249, 1.0, 1.84666),  # 15
        (228.654, 0.65, None),
        (0.0, 8.5459, None),
        (248.5826, 6.8772, 1.51443),
        (-7.7669, 1.0, 1.8042),
        (-1159.7397, 0.1, None),  # 20
        (33.1411, 3.0, 1.58144),
        (3486.3112, d22, None),  # 22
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
lens = build(table, epd=epd, angle=40.37)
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
