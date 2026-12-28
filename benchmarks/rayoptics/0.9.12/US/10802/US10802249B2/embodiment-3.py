"""US10802249B2/embodiment-3: zoom lens, 12 elements, 24.71 to 67.99 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.71, 4.12, 41.21, 0.7, 20.61, 2.2, 3.26, 3.1, 12.99, 7.69),
    2: (39.2, 4.12, 28.89, 10.68, 9.64, 3.24, 2.23, 2.89, 13.2, 17.6),
    3: (67.99, 4.12, 17.65, 23.47, 2.0, 4.47, 0.99, 1.19, 14.89, 35.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -1.68203e-05, -7.09048e-10, -7.56893e-10, 5.08527e-12),
    11: (0.0, 4.89251e-05, -1.42739e-07, 2.54589e-10, 3.45598e-12),
    15: (0.0, 2.6e-05, 1.52119e-07, -1.4025e-09, 6.25646e-12),
    21: (0.0, 1.33765e-05, -9.58993e-09, 4.94112e-11, 2.79758e-13),
    22: (0.0, 7.54582e-07, -2.62611e-08, 6.76732e-11, -1.38692e-13),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.432, 4.48, (1.804, 46.6)),  # 1
        (217.515, d2, None),
        (71.008, 1.3, (1.90043, 37.4)),
        (15.359, 9.94, None),
        (-178.801, 1.0, (1.497, 81.5)),  # 5
        (33.045, 0.49, None),
        (27.565, 2.64, (2.00069, 25.5)),
        (60.146, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (15.202, 6.48, (1.58313, 59.5)),  # 10
        (-31.166, 0.72, None),
        (-77.075, 0.8, (1.6228, 57)),
        (14.758, d13, None),
        (22.925, 4.38, (1.4971, 81.6)),
        (-31.451, d15, None),  # 15
        (-73.189, 4.5, (1.72916, 54.7)),
        (-12.078, 1.0, (2.00069, 25.5)),
        (-20.348, d18, None),
        (42.266, 0.8, (2.001, 29.1)),
        (18.398, d20, None),  # 20
        (-19.095, 1.5, (1.58313, 59.5)),
        (-232.858, 0.15, None),
        (-1348.178, 6.23, (1.92286, 20.9)),
        (-36.044, d24, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
