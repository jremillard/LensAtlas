"""Zoom lens, 11 elements, 5.11 to 7.52 mm, f/3.39 to 3.87. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d21
    1: (1.50737, 0.7, 14.38, 2.75, 8.17),
    2: (4.26739, 12.62, 2.43, 6.35, 13.23),
    3: (9.01541, 20.31, 1.2, 19.59, 4.84),
    4: (7.97864, 19.25, 1.0, 14.68, 8.9),
    5: (1.94315, 2.04, 8.52, 3.9, 10.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-4368.17, 7.84461e-05, -1.11803e-06, 4.37742e-09, 0.0),
    7: (-0.753573, 0.000338148, 1.09789e-05, 5.57043e-08, 0.0),
    12: (3.10477, -0.000834539, -3.11372e-05, 1.83787e-06, -2.66664e-07),
    19: (5.97792, -0.000162077, -2.19872e-08, -1.2432e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (48.562, 1.2, 1.84666),  # 1
        (24.861, 4.2, 1.48749),
        (-322.03, 0.2, None),
        (22.336, 2.8, 1.7725),
        (70.138, d5, None),  # 5
        (220.348, 1.1, 1.8596),
        (5.055, 3.6, None),
        (-11.343, 0.65, 1.58313),
        (259.998, 0.2, None),
        (18.72, 1.6, 1.92286),  # 10
        (-103.908, d11, None),
        (8.606, 2.0, 1.6854),
        (-88.984, 1.3, None),
        (0.0, 1.91, None),
        (20.814, 0.7, 1.92286),  # 15
        (7.381, 0.5, None),
        (17.325, 1.6, 1.51742),
        (-17.325, d18, None),
        (16.501, 2.1, 1.6854),
        (-34.252, 0.65, 1.92286),  # 20
        (-101.656, d21, None),  # 21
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
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.17)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=4.21)
out["ih_3"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
lens = build(table, epd=epd, angle=5.39)
out["ih_4"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
lens = build(table, epd=epd, angle=27.28)
out["ih_5"] = chief_ray_height(lens)
print(json.dumps(out))
