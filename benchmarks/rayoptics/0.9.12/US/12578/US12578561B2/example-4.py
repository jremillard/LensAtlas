"""Zoom lens, 16 elements, 14.42 to 23.29 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # entrance pupil diameter, d8, d11, d28
    1: (3.60551, 19.11, 10.68, 22.496958),
    2: (4.50081, 10.32, 8.35, 27.685634),
    3: (4.99936, 6.94, 7.26, 30.52279),
    4: (5.82066, 2.78, 5.72, 35.1377),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.5e-06, -3.56e-09, 2.17e-12, -5.59e-16, 0.0),
    2: (-1.0, 3.63e-06, 7.91e-09, 2.28e-11, -1.36e-13, 1.21e-16),
    4: (-1.0, 2.15e-05, 2.23e-08, 2.16e-11, 1.77e-13, -1e-16),
    27: (0.0, -2.41e-05, -4.89e-08, -1.02e-10, -7.59e-13, -3.14e-15),
}  # fmt: skip


def rows(d8, d11, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (151.5, 3.0, 1.58887),  # 1
        (16.04, 13.37, None),
        (88.74, 2.0, 1.743104),
        (27.44, 10.0, None),
        (-74.77, 1.5, 1.49782),  # 5
        (57.87, 0.15, None),
        (37.08, 5.77, 1.737999),
        (-644.56, d8, None),
        (32.64, 1.1, 2.0006),
        (19.01, 5.3, 1.64769),  # 10
        (210.3, d11, None),
        (28.61, 1.1, 1.85),
        (18.19, 6.08, 1.59349),
        (522.9, 1.95, None),
        (0.0, 2.88, None),  # 15
        (-66.86, 1.1, 1.95375),
        (25.72, 5.35, 1.84666),
        (-78.7, 0.4, None),
        (24.36, 6.27, 1.49782),
        (-54.74, 0.15, None),  # 20
        (43.1, 1.1, 1.83481),
        (16.9, 4.4, 1.49782),
        (73.95, 0.2, None),
        (31.23, 5.73, 1.49782),
        (-23.2, 1.1, 1.83481),  # 25
        (55.41, 3.93, None),
        (-68.43, 2.0, 1.85108),
        (-54.15, d28, None),  # 28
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
lens = build(table, epd=epd, angle=57.6)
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
