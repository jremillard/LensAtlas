"""Zoom lens, 13 elements, 14.26 to 99.05 mm, f/3.5 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d13, d19, d21, d23, d27
    1: (4.07429, 2.0, 23.992, 2.489, 2.594, 3.63, 1.123586),
    2: (7.516, 14.277, 8.813, 3.893, 7.308, 4.364, 1.252191),
    3: (17.6875, 26.978, 2.0, 13.003, 2.0, 5.723, 1.057977),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, 7.4222e-06, -9.8313e-09, 1.9918e-09),
    16: (0.0, 8.6528e-05, -1.1015e-08, -1.3227e-10),
    20: (0.0, -0.00011988, -9.386e-07, 0.0),
    21: (0.0, -0.00012049, -6.4789e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (53.353, 1.2, 1.8467),  # 1
        (34.674, 6.416, 1.497),
        (402.87, 0.1, None),
        (38.442, 4.236, 1.6968),
        (191.178, d5, None),  # 5
        (312.305, 0.8, 1.9108),
        (11.384, 4.798, None),
        (-33.732, 0.8, 1.7725),
        (34.947, 0.1, None),
        (21.959, 3.793, 1.8467),  # 10
        (-24.154, 0.854, None),
        (-18.083, 0.8, 1.8348),
        (-130.439, d13, None),
        (0.0, 0.1, None),
        (15.0, 2.454, 1.7308),  # 15
        (-64.765, 3.097, None),
        (-97.252, 0.8, 1.9037),
        (11.577, 4.36, 1.497),
        (-12.667, d19, None),
        (-968.683, 3.846, 1.5831),  # 20
        (-35.765, d21, None),
        (-66.082, 0.8, 1.8348),
        (22.247, d23, None),
        (35.757, 2.171, 1.6727),
        (-658.266, 13.5, None),  # 25
        (0.0, 4.2, 1.5168),
        (0.0, d27, None),  # 27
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
lens = build(table, epd=epd, angle=37.186)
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
