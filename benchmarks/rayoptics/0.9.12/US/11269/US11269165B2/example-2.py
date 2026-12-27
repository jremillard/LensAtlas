"""US11269165B2/example-2: zoom lens, 12 elements, 24.72 to 116.4 mm, f/4.04 to 7.31. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d18, d20, d22, d24
    1: (24.72, 4.04, 41.8, 0.7, 27.91, 3.43, 2.51, 12.74, 0.8, 14.15),
    2: (73.51, 5.99, None, 26.43, 4.42, 1.21, 5.52, 11.96, 7.78, 27.66),
    3: (116.4, 7.31, None, 39.45, 0.8, 1.22, 5.36, 12.11, 22.31, 31.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 3.44987e-05, -2.35349e-07, 2.95704e-09, -1.16526e-10, 8.76781e-13),
    21: (0.0, -4.51694e-05, 1.26365e-07, 1.24055e-09, -2.14786e-11, 9.63499e-14),
    22: (0.0, -5.11073e-05, 2.11344e-07, -7.26896e-10, -1.97768e-12, 1.61057e-14),
}  # fmt: skip


def rows(d3, d9, d15, d18, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (56.604, 5.09, (1.59282, 68.6)),
        (300.042, d3, None),
        (132.928, 1.15, (2.0509, 26.9)),
        (18.521, 7.53, None),  # 5
        (-41.495, 0.9, (1.497, 81.5)),
        (42.419, 1.25, None),
        (36.111, 3.47, (1.92286, 20.9)),
        (670.026, d9, None),
        (27.035, 2.54, (1.85883, 30)),  # 10
        (-180.437, 1.48, None),
        (21.693, 5.85, (1.48749, 70.2)),
        (-33.77, 0.7, (2.00069, 25.5)),
        (31.881, 2.54, None),
        (0.0, d15, None),  # 15: stop
        (17.291, 0.7, (1.90043, 37.4)),
        (9.388, 6.16, (1.61881, 63.9)),
        (-31.274, d18, None),
        (132.686, 0.6, (1.741, 52.6)),
        (17.363, d20, None),  # 20
        (-45.424, 1.8, (1.5311, 55.9)),
        (-6598.957, d22, None),
        (116.299, 3.5, (1.92286, 20.9)),
        (-168.312, d24, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
