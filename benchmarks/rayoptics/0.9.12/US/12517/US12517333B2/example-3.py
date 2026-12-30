"""Zoom lens, 8 elements, 24.71 to 48.52 mm, f/4.64 to 6.49. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d13, d16, d18
    1: (5.32543, 34.02, 14.34, 7.48, 16.96),
    2: (6.17687, 12.88, 17.31, 4.5, 26.97),
    3: (7.47612, 1.01, 17.82, 3.99, 36.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.84216e-06, 8.01311e-10, 5.12283e-11, -2.30863e-13, 5.59343e-16),
    17: (0.0, -4.3685e-05, -1.04709e-07, 1.10943e-09, -6.81115e-12, 1.19305e-14),
    18: (0.0, -4.39901e-05, -9.00326e-08, 9.46107e-10, -5.2884e-12, 9.00245e-15),
}  # fmt: skip


def rows(d6, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (232.845, 1.4, 1.62299),  # 1
        (19.941, 7.96, None),
        (111.062, 3.3, 1.5311),
        (51.12, 0.15, None),
        (27.285, 3.28, 1.85026),  # 5
        (42.225, d6, None),
        (21.725, 3.96, 1.95375),
        (1131.357, 2.85, None),
        (-46.823, 0.55, 1.8081),
        (20.233, 0.51, None),  # 10
        (60.58, 1.7, 1.804),
        (-36.758, 1.68, None),
        (0.0, d13, None),
        (0.0, 5.2, None),
        (-49.571, 2.22, 1.497),  # 15
        (-27.201, d16, None),
        (39.782, 3.43, 1.5311),
        (50.673, d18, None),  # 18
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
lens = build(table, epd=epd, angle=36.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=28.72)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=23.02)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
