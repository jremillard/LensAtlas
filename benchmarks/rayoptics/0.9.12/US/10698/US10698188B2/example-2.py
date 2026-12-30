"""Zoom lens, 13 elements, 28.1 to 81.2 mm, f/3.6 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d20, d24
    1: (7.80556, 3.0, 15.82, 10.03, 16.37),
    2: (8.5, 5.28, 9.46, 5.3, 29.76),
    3: (13.5333, 34.73, 1.2, 3.92, 42.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.19631e-07, -7.19631e-09, -3.84239e-11, -5.62787e-14),
    13: (0.0, -3.82892e-05, 2.39543e-08, -4.31977e-09, 5.50769e-11),
    22: (0.0, 1.98292e-06, -5.9906e-08, 5.18983e-10, -1.30187e-12),
}  # fmt: skip


def rows(d3, d9, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (49.8244, 2.0, 1.80518),  # 1
        (35.6484, 9.11, 1.63854),
        (181.0912, d3, None),
        (95.5564, 1.5, 1.804),
        (14.4419, 8.8, None),  # 5
        (-104.0414, 1.0, 1.6968),
        (31.0596, 0.1, None),
        (22.6472, 4.0, 1.7552),
        (210.8334, d9, None),
        (23.4456, 3.0, 1.618),  # 10
        (-658.7055, 4.96, None),
        (0.0, 0.5, None),
        (145.1295, 4.0, 1.61881),
        (-13.9631, 1.0, 1.7552),
        (-29.2259, 2.0, None),  # 15
        (-65.0, 2.8, 1.7552),
        (-13.1839, 1.0, 1.6727),
        (39.0356, 2.0, None),
        (-298.7544, 2.0, 1.51823),
        (-27.2336, d20, None),  # 20
        (-250.0, 4.0, 1.58913),
        (-31.3591, 3.7, None),
        (-21.5784, 2.2, 1.58913),
        (-1521.852, d24, None),
        (0.0, 2.0, 1.5168),  # 25
        (0.0, 0.1, None),  # 26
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
lens = build(table, epd=epd, angle=39.3)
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
