"""Zoom lens, 7 elements, 4.762 to 16.552 mm, f/2.88 to 5.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d11, d13, d15
    1: (1.65367, 14.5363, 2.7689, 4.5375, 0.90253),
    2: (2.32227, 5.7926, 7.9799, 4.1518, 0.900029),
    3: (2.92029, 1.356, 17.7164, 2.4331, 0.96509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.5041, 0.001005, -3.77e-05, 1.551e-06, -1.04e-08, -8.23e-10, 1.458e-11),
    3: (0.0, 0.0001068, -2.41e-05, 1.066e-06, -1.34e-08, -3.81e-10, 8.462e-12),
    6: (-0.206055, -0.000338, 2.708e-05, -9.01e-06, 1.047e-06, 0.0, 0.0),
    12: (0.0, 7.133e-05, 1.092e-05, -8.95e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.000484, -2.97e-05, 4.478e-06, -3.54e-07, 8.473e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (32.85931, 1.0, 1.9),  # 1
        (5.24553, 1.5147, None),
        (8.11887, 1.6, 2.14),
        (13.20028, d4, None),
        (0.0, 0.35, None),  # 5
        (4.51384, 2.1, 1.80359),
        (-22.0327, 0.4, 1.80518),
        (4.05898, 0.4769, None),
        (15.44748, 1.1441, 1.7725),
        (-15.44748, 0.4, 1.84666),  # 10
        (-17.21651, d11, None),
        (34.991, 1.52, 1.66547),
        (-20.18062, d13, None),
        (0.0, 0.78, 1.5168),
        (0.0, d15, None),  # 15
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
lens = build(table, epd=epd, angle=38.101)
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
