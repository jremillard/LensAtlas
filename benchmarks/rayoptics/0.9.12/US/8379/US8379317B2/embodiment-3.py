"""Zoom lens, 11 elements, 5.3507 to 24.8617 mm, f/1.97246 to 3.35695. RayOptics 0.9.12.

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
    1: (2.7127, 0.3508, 22.3793, 2.6591, 6.463904),
    2: (3.79748, 3.6006, 12.4426, 3.8513, 7.555612),
    3: (7.40604, 11.2367, 0.5008, 13.4013, 8.504179),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000135325, 9.2189e-07, 5.32851e-08, -7.43092e-10),
    6: (0.0, -0.000257646, -1.83474e-06, 1.26617e-07, -2.03744e-09),
    11: (0.0, -0.000296873, 1.43464e-07, -1.07913e-06, 4.06193e-08),
    16: (0.0, 2.2139e-05, -9.44767e-06, 0.0, 0.0),
    17: (0.0, 7.98058e-05, -6.02891e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (22.965, 3.333, 1.65368),  # 1
        (179.712, d2, None),
        (-1718.228, 0.4, 1.67154),
        (7.658, 3.392, None),
        (80.385, 0.5, 1.69384),  # 5
        (11.183, 1.65, None),
        (14.838, 1.322, 1.93902),
        (39.231, d8, None),
        (7.585, 2.253, 1.85318),
        (65.228, 0.157, None),  # 10
        (8.678, 1.779, 1.772),
        (-25.949, 0.008, 1.56732),
        (-25.949, 0.3, 1.92639),
        (5.196, 1.635, None),
        (0.0, 1.473, None),  # 15
        (-11.242, 0.4, 1.50379),
        (-20.455, 0.1, None),
        (30.807, 1.272, 1.487),
        (-13.25, d19, None),
        (16.608, 1.114, 1.82613),  # 20
        (111.902, d21, None),  # 21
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
lens = build(table, epd=epd, angle=36.8516)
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
