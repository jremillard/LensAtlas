"""Zoom lens, 10 elements, 4.39 to 20.45 mm, f/3.51 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d19, d21
    1: (1.25071, 0.6, 9.57, 9.86, 1.8, 2.97),
    2: (2.03471, 5.83, 4.34, 6.04, 5.99, 2.6),
    3: (3.40833, 9.67, 0.5, 1.05, 10.93, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.49688e-05, -1.66327e-07, -1.53468e-09, 1.83307e-10),
    5: (0.0, -4.43998e-05, 6.79485e-07, -8.1212e-09, -1.64936e-10),
    6: (0.0, 6.4555e-05, 9.91432e-07, -1.73289e-08, -3.66996e-11),
    7: (0.0, 0.000132656, -1.01545e-06, 1.97526e-08, -6.8632e-10),
    12: (0.0, -0.000342007, -4.57563e-06, -3.60841e-07, 0.0),
    15: (0.0, -0.000391152, -6.95999e-07, 1.50407e-07, -5.07404e-09),
    16: (0.0, 0.000361646, -3.02044e-06, 3.29434e-07, -7.68518e-09),
}  # fmt: skip


def rows(d6, d11, d14, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 2.00069),  # 1
        (11.397, 2.42, None),
        (0.0, 9.5, 1.90366),
        (0.0, 0.2, None),
        (18.943, 2.8, 1.6968),  # 5
        (-13.861, d6, None),
        (-21.431, 0.69, 1.83481),
        (18.21, 0.34, None),
        (43.1, 1.5, 1.92286),
        (-13.479, 0.7, 1.883),  # 10
        (18.361, d11, None),
        (6.504, 1.3, 1.59551),
        (9.104, 0.63, None),
        (0.0, d14, None),
        (7.779, 3.72, 1.497),  # 15
        (-10.481, 0.15, None),
        (11.752, 3.13, 1.77377),
        (-12.412, 1.42, 2.0033),
        (5.701, d19, None),
        (11.5, 2.0, 1.497),  # 20
        (-115.635, d21, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
lens = build(table, epd=epd, angle=48.65)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=23.04)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=11.15)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
