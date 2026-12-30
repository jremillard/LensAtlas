"""Zoom lens, 11 elements, 4.64 to 61.17 mm, f/3.44 to 6.13. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d5, d11, d18, d22, d26
    1: (1.34884, 0.9, 12.4583, 5.1924, 3.8891, 0.550128),
    2: (5.19057, 15.933, 1.7867, 5.5906, 12.4912, 0.546043),
    3: (9.97879, 22.0994, 0.4999, 19.6169, 2.2935, 0.532404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.4336, -0.000172762, -4.46945e-06, 0.0, 0.0),
    19: (0.0, 4.70223e-05, 5.7466e-07, 2.14665e-09, 8.73283e-10),
}  # fmt: skip


def rows(d5, d11, d18, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (51.3271, 0.8, 1.92286),  # 1
        (31.24, 2.65, 1.49782),
        (-178.5385, 0.1, None),
        (22.5055, 2.05, 1.72916),
        (62.7756, d5, None),  # 5
        (-313.8859, 0.7, 1.883),
        (5.3812, 2.1, None),
        (-35.2565, 0.6, 1.883),
        (11.7404, 0.4, None),
        (9.568, 1.4, 1.94595),  # 10
        (61.9775, d11, None),
        (0.0, 0.7, None),
        (4.9052, 1.5, 1.77377),
        (79.3207, 0.8, None),
        (10.9134, 0.5, 2.00069),  # 15
        (4.0389, 0.35, None),
        (7.9088, 1.5, 1.49782),
        (-27.7252, d18, None),
        (17.9009, 1.8, 1.77377),
        (-37.8473, 0.2, None),  # 20
        (-23.5026, 0.6, 1.84666),
        (-191.9692, d22, None),
        (0.0, 0.21, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.5, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
lens = build(table, epd=epd, angle=42.16)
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
