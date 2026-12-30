"""Zoom lens, 14 elements, 14 to 100 mm, f/3.6 to 5.7. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d14, d20, d22, d25, d27
    1: (3.88889, 1.324, 21.043, 7.911, 2.802, 11.554, 1.074176),
    2: (7.4844, 12.639, 8.844, 6.367, 4.346, 22.038, 1.0487),
    3: (17.5439, 24.576, 1.97, 8.513, 2.2, 27.417, 0.979118),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.26008e-06, -1.12461e-07, -7.12245e-09),
    11: (0.0, -4.13799e-05, -1.90824e-07, -8.43392e-09),
    16: (0.0, -3.83814e-05, -1.45574e-08, 4.00546e-09),
    17: (0.0, 3.32806e-05, 3.50436e-07, 2.45802e-09),
}  # fmt: skip


def rows(d5, d14, d20, d22, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (48.898, 1.8, 1.84666),  # 1
        (32.654, 6.169, 1.497),
        (272.082, 0.3, None),
        (32.035, 4.572, 1.6968),
        (109.041, d5, None),  # 5
        (269.01, 1.2, 1.91082),
        (9.488, 5.286, None),
        (-219.618, 0.8, 1.7725),
        (25.498, 0.504, None),
        (23.223, 2.903, 1.84666),  # 10
        (-80.599, 1.0, None),
        (-46.624, 0.8, 1.83481),
        (33.992, 1.609, 1.84666),
        (0.0, d14, None),
        (0.0, 0.93, None),  # 15
        (10.618, 3.818, 1.73077),
        (-82.008, 1.817, None),
        (-89.945, 1.057, 1.90366),
        (7.459, 4.867, 1.497),
        (-24.493, d20, None),  # 20
        (30.345, 2.867, 1.58313),
        (-51.375, d22, None),
        (-72.731, 1.0, 1.83481),
        (20.048, 1.834, 1.6727),
        (73.09, d25, None),  # 25
        (0.0, 4.2, 1.5168),
        (0.0, d27, None),  # 27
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
lens = build(table, epd=epd, angle=37.686)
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
