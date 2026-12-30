"""Zoom lens, 19 elements, 24.72 to 193.991 mm, f/4.12 to 6.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d14, d22, d28, d31, d35
    1: (5.99842, 1.5, 18.83905, 12.23175, 5.54311, 10.05055, 11.755261),
    2: (8.94808, 17.29645, 10.91446, 6.39417, 4.42699, 17.0046, 22.417152),
    3: (16.4143, 38.92328, 4.55495, 3.18615, 5.70823, 18.93085, 30.66632),
    4: (29.8446, 54.52847, 1.10018, 1.47844, 2.00068, 24.34574, 38.487233),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, 3.13017e-05, -1.0309e-07, 6.53525e-10, -2.5783e-12, 3.2673e-15),
    31: (0.0, -6.66636e-06, 5.10546e-08, 1.72567e-11, -2.40595e-12, 9.8445e-15),
    33: (0.0, -1.93366e-06, -2.0575e-08, 8.81224e-11, -2.94021e-13, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d28, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (185.7354, 2.0, 1.90366),  # 1
        (75.9813, 1.0263, None),
        (81.5981, 6.4204, 1.59319),
        (-494.4016, 0.1, None),
        (59.132, 6.13, 1.59319),  # 5
        (390.1369, d6, None),
        (236.0277, 1.25, 1.95375),
        (19.0394, 5.0675, None),
        (-46.67, 1.1, 1.755),
        (68.1612, 0.4169, None),  # 10
        (37.121, 3.384, 1.92286),
        (-52.558, 0.5124, None),
        (-32.9357, 1.0, 1.816),
        (416.8076, d14, None),
        (0.0, 2.0, None),  # 15
        (39.8204, 2.5136, 1.90265),
        (-292.5261, 0.5, None),
        (36.7161, 1.0, 2.001),
        (20.9452, 3.3404, 1.57957),
        (-76.062, 1.4447, None),  # 20
        (-35.5626, 1.0, 1.95375),
        (-290.1606, d22, None),
        (37.1374, 4.6344, 1.83481),
        (-37.1374, 1.0, 1.90366),
        (-308.9768, 0.1, None),  # 25
        (31.6449, 2.7756, 1.95375),
        (15.2741, 8.703, 1.4971),
        (-40.3095, d28, None),
        (1365.4927, 3.0634, 1.84666),
        (-35.3251, 1.0, 1.85135),  # 30
        (32.6144, d31, None),
        (-16.9998, 1.4, 1.8208),
        (-22.5398, 0.1, None),
        (626.7496, 3.553, 1.68376),
        (-77.6296, d35, None),  # 35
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
lens = build(table, epd=epd, angle=42.587)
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
