"""Zoom lens, 18 elements, 8.032 to 246.913 mm, f/1.99 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, object distance, d6, d8, d15, d24, d29
    1: (4.03618, 1e10, 1.073, 0.882, 75.419, 21.213, 3.765),
    2: (58.323, 1e10, 26.756, 47.655, 2.963, 23.671, 1.307),
    3: (61.5743, 1738.228, 26.756, 47.655, 2.963, 9.157, 15.821),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    28: (0.0, -9.3951927e-06, 8.3367185e-08, -3.6638018e-08, -3.1394568e-10, -2.0811065e-11, -5.7859756e-12, -3.6442843e-13, -1.0891422e-14, -2.3484636e-16, 6.1094503e-17, -9.8092432e-18, 4.7880867e-20, -6.0990371e-20, 4.3671214e-21, 3.1738042e-22, -5.6697145e-23, -8.4676798e-25),
    29: (0.0, 2.9136111e-06, 6.6626898e-08, -3.1379232e-08, -7.7459816e-10, 3.104233e-11, -6.1258644e-12, -1.1534842e-13, -2.2911266e-14, -3.8998876e-16, 6.0529924e-18, 2.0754042e-18, 1.8844804e-19, -3.557309e-20, -2.3849171e-21, -2.1716572e-22, 1.7165118e-23, -3.9389188e-25),
}  # fmt: skip


def rows(d6, d8, d15, d24, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (122.62116, 2.28, 1.98705),  # 1
        (69.59668, 1.0, None),
        (70.50762, 11.515, 1.43875),
        (-3729.96906, 0.12, None),
        (82.56202, 5.485, 1.85396),  # 5
        (205.91863, d6, None),
        (58.76925, 5.71, 1.44063),
        (488.4911, d8, None),
        (127.33072, 1.0, 2.0674),
        (13.3961, 7.438, None),  # 10
        (-64.91464, 6.678, 2.02239),
        (-15.02111, 0.97, 1.90252),
        (46.58972, 0.12, None),
        (22.33358, 3.858, 1.4563),
        (174.12062, d15, None),  # 15
        (0.0, 3.008, None),
        (54.61939, 3.902, 1.85896),
        (-57.45406, 1.668, 1.79274),
        (46.9213, 1.0, None),
        (55.77855, 9.353, 1.50261),  # 20
        (-80.84278, 0.289, None),
        (62.04859, 4.647, 1.52815),
        (-41.31417, 1.019, 1.79709),
        (89.42237, d24, None),
        (83.33265, 8.865, 1.50261),  # 25
        (-23.04442, 0.974, 1.79286),
        (-106.64215, 0.251, None),
        (63.62005, 7.583, 1.58313),
        (-28.81766, d29, None),
        (-35.16286, 1.1, 1.79919),  # 30
        (29.16984, 7.227, 1.53176),
        (-23.33809, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 7.352, None),  # 35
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=35.1)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=1.1)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
