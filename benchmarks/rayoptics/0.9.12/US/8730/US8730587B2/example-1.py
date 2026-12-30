"""Zoom lens, 13 elements, 4.143 to 47.02 mm, f/1.83 to 2.84. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d22
    1: (2.26189, 0.7, 28.277, 19.16483, 1.97117),
    2: (6.17006, 17.80941, 11.17465, 12.60927, 8.52073),
    3: (16.5288, 27.17715, 1.79985, 6.8054, 14.3306),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.00013796, -3.4249e-06, 7.1817e-10),
    9: (0.0, -0.00027228, -4.6717e-06, 3.7336e-08),
    14: (0.0, -0.00011404, -1.0637e-06, 5.9473e-10),
    15: (0.0, 7.6388e-05, -9.1278e-07, 0.0),
    24: (0.0, 0.00029911, -9.6034e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (52.1523, 1.3, 1.84666),  # 1
        (32.6, 9.3, 1.497),
        (600.0, 0.15, None),
        (32.822, 5.6, 1.72916),
        (110.0, d5, None),  # 5
        (150.0, 1.1, 1.7725),
        (6.8228, 4.6938, None),
        (-17.6865, 1.1, 1.53368),
        (-200.0, 0.3922, None),
        (-27.0451, 1.0, 1.59282),  # 10
        (28.3556, 2.5, 1.94594),
        (-81.3172, d12, None),
        (0.0, 0.7, None),
        (11.6202, 3.2, 1.53368),
        (-19.73, 0.2, None),  # 15
        (35.8407, 0.7, 1.84666),
        (12.8354, d17, None),
        (22.98, 3.4, 1.762),
        (-37.4988, 0.15, None),
        (13.6117, 3.9, 1.58313),  # 20
        (-24.5294, 0.7, 1.80518),
        (12.9572, d22, None),
        (21.2494, 2.0, 1.53368),
        (-36.3228, 2.7, None),
        (0.0, 1.0, 1.51633),  # 25
        (0.0, 0.3, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.4964, None),  # 28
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
lens = build(table, epd=epd, angle=37.7)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
