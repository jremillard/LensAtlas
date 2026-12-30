"""Zoom lens, 9 elements, 4.4 to 21.2 mm, f/2.43 to 3.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d15, d17, d21
    1: (1.80955, 0.49807, 22.18679, 6.17678, 2.49497, 0.600154),
    2: (2.52515, 4.18722, 13.00892, 7.20589, 3.86506, 0.600369),
    3: (3.74824, 12.31924, 6.87625, 9.05623, 5.63932, 0.600519),
    4: (5.51265, 21.40722, 3.3095, 14.11032, 6.52962, 0.600626),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.6981e-08, 1.3328e-10, 0.0),
    5: (0.0, -4.347e-05, 1.6296e-06, -3.6231e-08),
    11: (0.0, -0.00024881, 0.0, 0.0),
    12: (0.0, 0.00017432, 1.7562e-06, 0.0),
    16: (0.0, -0.00011121, 1.2301e-07, 0.0),
    17: (0.0, -0.00011049, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (50.0693, 0.8, 1.92286),  # 1
        (37.678, 3.15, 1.76802),
        (-543.3419, d3, None),
        (81.3891, 0.8, 1.8061),
        (7.1092, 4.6, None),  # 5
        (-28.8036, 0.4, 1.882997),
        (35.1263, 0.2, None),
        (17.7515, 2.0, 1.94595),
        (683.8801, d9, None),
        (0.0, 0.3, None),  # 10
        (7.0892, 2.4, 1.59201),
        (-23.8459, 0.2, None),
        (7.3482, 2.0, 1.754999),
        (-8.053, 0.4, 1.800999),
        (4.4024, d15, None),  # 15
        (12.5, 2.0, 1.7433),
        (68.9906, d17, None),
        (0.0, 0.21, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
lens = build(table, epd=epd, angle=44.2523)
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
