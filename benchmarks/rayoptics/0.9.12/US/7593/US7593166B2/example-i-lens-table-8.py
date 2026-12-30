"""Zoom lens, 7 elements, 4.747 to 16.557 mm, f/2.86 to 5.65. RayOptics 0.9.12.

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
    1: (1.65849, 14.5402, 2.7747, 4.4536, 0.898413),
    2: (2.35263, 5.5848, 7.6153, 4.3595, 0.855095),
    3: (2.92999, 1.356, 17.6378, 2.4331, 0.870941),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.49182, 0.001008, -3.78e-05, 1.555e-06, -1.02e-08, -8.12e-10, 1.52e-11),
    3: (0.0, 0.0001087, -2.41e-05, 1.066e-06, -1.34e-08, -3.75e-10, 8.838e-12),
    6: (-0.212911, -0.000365, 2.488e-05, -8.4e-06, 9.511e-07, 0.0, 0.0),
    12: (0.0, 5.012e-05, 9.456e-06, -8.34e-07, 0.0, 0.0, 0.0),
    13: (0.0, 0.0004469, -3.48e-05, 4.387e-06, -3.34e-07, 8.036e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (34.4187, 1.0, 1.9),  # 1
        (5.19221, 1.4773, None),
        (8.06609, 1.6, 2.14),
        (13.45253, d4, None),
        (0.0, 0.35, None),  # 5
        (4.39428, 2.1, 1.80359),
        (-24.62172, 0.4, 1.80518),
        (3.94896, 0.4769, None),
        (17.44025, 0.4, 1.84666),
        (15.55812, 1.1441, 1.7725),  # 10
        (-15.55812, d11, None),
        (34.991, 1.52, 1.66547),
        (-19.99, d13, None),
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
lens = build(table, epd=epd, angle=38.2374)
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
