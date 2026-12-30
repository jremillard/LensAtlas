"""Zoom lens, 19 elements, 8.25 to 229.575 mm, f/1.97 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter, object distance, d8, d10, d17, d28, d33
    1: (4.18782, 1e10, 1.214, 1.365, 70.932, 19.033, 5.945),
    2: (61.719, 1e10, 28.054, 40.935, 4.522, 23.528, 1.45),
    3: (57.2506, 1642.129, 28.054, 40.935, 4.522, 7.872, 17.106),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    32: (0.0, -3.0760279e-06, 2.0812588e-09, -9.8483222e-09, 2.4295213e-10, -1.832575e-11, -2.5091629e-12, -1.321303e-13, -5.3440011e-15, 5.1575574e-16, 4.7963535e-18, -5.6358635e-18, 2.0339815e-19, -3.6599702e-20, 1.1107915e-22, 5.6219111e-22, -2.2779067e-23, -8.4919578e-25),
    33: (0.0, 1.1306977e-06, 1.6201762e-08, -1.0645349e-08, 1.2627966e-10, -1.2952721e-12, -2.9581299e-12, -5.5736599e-14, -1.0600492e-14, 1.618129e-16, -4.1497886e-17, 1.9112706e-18, 2.2375299e-19, 1.9948034e-21, -1.6968432e-21, -5.0282649e-23, 1.5712362e-23, -1.0465125e-24),
}  # fmt: skip


def rows(d8, d10, d17, d28, d33):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (177.68796, 2.8, 1.85883),  # 1
        (73.18677, 1.0, None),
        (73.18677, 10.009, 1.43875),
        (658.04596, 0.12, None),
        (122.36861, 6.458, 1.43875),  # 5
        (-8597.22391, 0.12, None),
        (74.60476, 5.452, 1.8168),
        (169.49126, d8, None),
        (72.43647, 3.591, 1.55032),
        (220.01653, d10, None),  # 10
        (158.44265, 1.0, 2.001),
        (14.07192, 7.704, None),
        (-78.01643, 6.498, 1.94595),
        (-15.15951, 0.97, 1.90043),
        (47.15596, 0.12, None),  # 15
        (24.33689, 3.628, 1.57761),
        (99.09638, d17, None),
        (0.0, 5.75, None),
        (50.79214, 3.519, 1.85896),
        (-96.64659, 1.885, None),  # 20
        (-38.4754, 1.673, 1.8),
        (36.30227, 1.593, None),
        (47.58788, 4.268, 1.51708),
        (-72.53234, 0.12, None),
        (42.05408, 8.163, 1.49701),  # 25
        (-39.60207, 0.5, None),
        (685.96, 0.9, 1.8),
        (34.5101, d28, None),
        (83.33334, 5.255, 1.51708),
        (-28.57526, 0.8, 1.85),  # 30
        (-80.13641, 0.12, None),
        (52.5109, 5.979, 1.58313),
        (-47.41804, d33, None),
        (-43.26011, 1.1, 1.8),
        (36.04142, 5.0, 1.5653),  # 35
        (-29.59894, 2.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 8.735, None),  # 39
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
lens = build(table, epd=epd, angle=34.7)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=1.3)
out["ih_2"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=distance)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=1.2)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
