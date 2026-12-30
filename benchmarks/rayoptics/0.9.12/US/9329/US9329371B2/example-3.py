"""Zoom lens, 10 elements, 4.4 to 26.5 mm, f/2.38 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d17, d19, d23
    1: (1.85089, 0.5, 16.01226, 4.46719, 3.87917, 0.600119),
    2: (2.50859, 3.14652, 9.79785, 6.57931, 4.9366, 0.600153),
    3: (3.56589, 8.0861, 5.31731, 9.88487, 6.65675, 0.600214),
    4: (5.70695, 16.69326, 2.35001, 21.33489, 4.98046, 0.600414),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -0.00017393, 2.2003e-06, -3.0346e-07),
    11: (0.0, -0.00022262, 0.0, 0.0),
    12: (0.0, 0.00022223, 8.3601e-07, 0.0),
    18: (0.0, 2.1399e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (39.9123, 0.8, 1.92286),  # 1
        (23.0576, 3.2196, 1.882997),
        (4052.2893, d3, None),
        (76.7137, 0.8, 1.8061),
        (5.5125, 4.0878, None),  # 5
        (-12.7616, 0.4, 1.754998),
        (112.2377, 0.2, None),
        (19.5926, 1.5432, 1.945944),
        (-148.8716, d9, None),
        (0.0, 0.3, None),  # 10
        (7.2972, 2.0489, 1.6935),
        (-29.3123, 0.2, None),
        (10.7162, 2.1519, 1.49782),
        (-21.7754, 0.4288, 1.903658),
        (6.3577, 0.9862, None),  # 15
        (71.0409, 1.4296, 1.49782),
        (-9.4623, d17, None),
        (13.32, 1.6353, 1.592014),
        (40.0, d19, None),
        (0.0, 0.21, 1.51633),  # 20
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),
        (0.0, d23, None),  # 23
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
lens = build(table, epd=epd, angle=44.2967)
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
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
