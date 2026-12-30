"""Zoom projection lens, 25 elements, -5.439 to --5.4391 to -5.834 mm, f/-1.99438 to -1.99519, f/-1.99 to -2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 39
DISTANCE = 1080.0  # of the object

POSITIONS = {  # entrance pupil diameter, d30, d36, d45, d51, d53
    1: (2.72721, 98.844, 2.0005, 3.0311, 16.3667, 1.718164),
    2: (2.81626, 93.2447, 7.5998, 2.6032, 16.7946, 1.726298),
    3: (2.92403, 86.3781, 14.4664, 2.0, 17.3978, 1.735882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 7.56283e-07, -7.89853e-08, 1.03168e-10, -2.03953e-13, 1.61052e-16),
    8: (-0.825316, -7.92622e-06, -1.123e-07, -1.78382e-10, 5.29776e-13, 7.12021e-16),
    17: (0.0, 4.3012e-07, 1.36064e-08, -2.16679e-10, 8.3003e-13, -8.4535e-16),
    18: (0.0, 1.04919e-05, 1.31013e-08, 7.83133e-11, -3.79608e-13, 1.00893e-15),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (82.5578, 4.5, 1.84666),  # 1
        (44.5516, 11.0665, None),
        (69.3303, 8.523, 1.85883),
        (133.6722, 0.2001, None),
        (50.8536, 2.5, 1.87071),  # 5
        (24.2473, 6.5056, None),
        (24.0086, 2.6, 1.5856),
        (12.3209, 12.8671, None),
        (80.8965, 3.521, 1.5168),
        (-222.8288, 6.2201, None),  # 10
        (-290.6136, 2.9652, 1.61997),
        (-44.671, 0.8747, None),
        (137.6019, 7.9519, 1.437),
        (-22.2085, 1.9411, None),
        (-26.194, 1.5, 1.86966),  # 15
        (413.8465, 3.9906, None),
        (-44.706, 7.0306, 1.80755),
        (-21.4826, 2.2707, None),
        (601.5198, 13.5571, 1.497),
        (-42.8792, 8.6925, None),  # 20
        (100.4019, 8.1795, 1.92286),
        (-2603.8727, 0.2, None),
        (38.3761, 14.1834, 1.92286),
        (84.6511, 14.8268, None),
        (-242.3425, 5.0, 1.80809),  # 25
        (38.7275, 9.9489, None),
        (-42.2554, 10.0, 1.77047),
        (144.6608, 20.2751, None),
        (-132.289, 12.064, 1.85451),
        (-44.6897, d30, None),  # 30
        (189.9211, 6.1008, 1.7725),
        (-189.9211, 45.816, None),
        (-58.718, 1.5, 1.5927),
        (58.718, 2.8637, None),
        (67.66, 8.0009, 1.497),  # 35
        (-48.0588, d36, None),
        (30.138, 6.1448, 1.673),
        (75.3002, 1.9243, None),
        (0.0, 0.2, None),
        (39.0096, 1.5, 1.5168),  # 40
        (19.5314, 28.219, None),
        (-25.3382, 1.5, 1.738),
        (-275.5285, 1.1058, None),
        (277.8417, 8.0178, 1.437),
        (-29.6187, d45, None),  # 45
        (68.9365, 7.8266, 1.497),
        (-68.9365, 1.3051, None),
        (63.6618, 1.8, 1.738),
        (31.8926, 3.1823, None),
        (37.3083, 10.1866, 1.437),  # 50
        (-78.8143, d51, None),
        (0.0, 31.9, 1.5168),
        (0.0, d53, None),  # 53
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
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=67.2435)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
