"""Zoom lens, 19 elements, 24.616 to 194.013 mm, f/4.12 to 6.5. RayOptics 0.9.12.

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
    1: (5.97476, 1.562, 19.428, 13.086, 4.931, 9.947, 11.755488),
    2: (16.6508, 40.013, 4.423, 3.754, 5.545, 18.665, 31.169797),
    3: (29.8298, 56.454, 1.154, 1.522, 1.907, 24.534, 39.035683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, 2.86e-05, -1.68e-07, 2.77e-09, -2.49e-11, 7.74e-14),
    31: (0.0, -7.57279e-06, 1.58867e-07, -2.59261e-09, 2.08033e-11, -5.7658e-14),
    33: (0.0, -7.21237e-07, -1.27431e-08, 8.85331e-11, -2.09373e-13, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d28, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (198.3738, 1.7, 1.90366),  # 1
        (78.6477, 0.867, None),
        (81.6837, 6.232, 1.59319),
        (-439.3499, 0.1, None),
        (64.3082, 5.536, 1.59319),  # 5
        (450.3005, d6, None),
        (223.6808, 1.1, 1.90265),
        (19.0643, 5.167, None),
        (-52.463, 1.0, 1.68348),
        (49.3763, 0.579, None),  # 10
        (34.8596, 3.123, 1.92286),
        (-79.4803, 0.778, None),
        (-33.9609, 0.902, 1.816),
        (-2925.8296, d14, None),
        (0.0, 2.0, None),  # 15
        (42.7215, 2.329, 1.90265),
        (-223.0185, 0.5, None),
        (36.5396, 1.0, 2.001),
        (20.7582, 3.544, 1.57957),
        (-71.5423, 1.387, None),  # 20
        (-37.2902, 1.001, 1.95375),
        (-437.7011, d22, None),
        (37.7178, 4.779, 1.83481),
        (-37.7178, 1.0, 1.90366),
        (-338.6189, 0.1, None),  # 25
        (31.18, 3.102, 1.95375),
        (15.3467, 8.806, 1.4971),
        (-42.8635, d28, None),
        (490.7749, 3.221, 1.84666),
        (-34.2166, 1.001, 1.85135),  # 30
        (31.3962, d31, None),
        (-18.5849, 1.4, 1.85135),
        (-25.9396, 0.1, None),
        (179.9029, 3.8234, 1.68376),
        (-92.9069, d35, None),  # 35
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
lens = build(table, epd=epd, angle=43.2685)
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
