"""Zoom lens, 13 elements, 4.4072 to 38.5491 mm, f/2.67906 to 5.50315. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d4, d10, d21, d23
    1: (1.64505, 0.2508, 22.7508, 3.5948, 4.979291),
    2: (3.58876, 10.0642, 6.634, 5.8407, 8.414132),
    3: (7.00492, 18.9272, 0.5008, 19.2513, 5.547712),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000281259, 6.1776e-06, -7.73502e-08, 3.26589e-10),
    6: (0.0, -0.000315341, -5.45723e-06, 2.18153e-07, -5.06461e-09),
    11: (0.0, -3.66737e-05, -6.96061e-06, 6.76429e-07, -2.83645e-08),
    18: (0.0, 0.00569582, -0.000165211, -3.59569e-06, 4.26675e-08),
    19: (0.0, 0.00513051, -0.000188291, 0.0, 0.0),
    22: (0.0, -0.000579573, 2.86286e-05, -7.17748e-07, 0.0),
    23: (0.0, -0.000545657, 3.58017e-05, -8.85125e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (26.216, 0.5, 1.99),  # 1
        (18.18, 0.01, 1.56732),
        (18.18, 3.218, 1.883),
        (92.503, d4, None),
        (33.926, 0.4, 1.883),  # 5
        (7.705, 3.116, None),
        (-200.0, 0.5, 1.88237),
        (9.802, 1.297, None),
        (13.127, 1.791, 1.99),
        (55.264, d10, None),  # 10
        (7.746, 1.537, 1.84075),
        (282.981, 0.15, None),
        (6.511, 1.803, 1.72141),
        (-13.245, 0.008, 1.56732),
        (-13.245, 0.3, 1.91333),  # 15
        (4.606, 1.442, None),
        (0.0, 1.704, None),
        (-5.242, 0.4, 1.6077),
        (-8.587, 0.1, None),
        (17.822, 1.501, 1.487),  # 20
        (-9.156, d21, None),
        (8.254, 1.195, 1.48714),
        (16.352, d23, None),  # 23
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
lens = build(table, epd=epd, angle=43.3094)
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
