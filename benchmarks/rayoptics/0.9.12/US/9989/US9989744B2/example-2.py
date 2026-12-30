"""Zoom lens, 16 elements, 10.3 to 97 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d13, d16, d22, d27
    1: (2.94286, 2.0, 18.865, 5.283, 2.502, 7.241, 14.350639),
    2: (9.61538, 30.607, 3.375, 4.127, 3.658, 3.302, 33.716305),
    3: (17.3214, 41.889, 2.0, 1.4, 6.385, 3.3, 35.289715),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -2.03e-06, 2.6e-08, -4.85e-10),
    20: (0.0, 2.72e-05, -6.63e-08, 0.0),
    23: (0.0, -9.13e-06, 3.14e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (161.271, 1.6, 1.95),  # 1
        (49.424, 6.736, 1.49782),
        (-163.134, 0.1, None),
        (42.661, 5.13, 1.804),
        (174.429, d5, None),  # 5
        (81.138, 1.2, 1.816),
        (8.43, 3.674, None),
        (-20.479, 1.0, 1.883),
        (120.0, 0.1, None),
        (20.642, 3.336, 1.80809),  # 10
        (-21.855, 1.0, 1.83481),
        (-2443.66, d12, None),
        (0.0, d13, None),
        (32.818, 1.0, 1.954),
        (12.652, 3.417, 1.75484),  # 15
        (-38.178, d16, None),
        (14.363, 4.402, 1.49782),
        (-19.407, 1.0, 1.88087),
        (-31.773, 2.035, None),
        (-36.627, 1.0, 1.883),  # 20
        (7.873, 2.75, 1.95),
        (20.46, d22, None),
        (34.272, 3.115, 1.618),
        (-25.939, 0.1, None),
        (29.742, 4.552, 1.58144),  # 25
        (-10.558, 1.2, 1.954),
        (-228.6, d27, None),  # 27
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
lens = build(table, epd=epd, angle=39.9)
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
