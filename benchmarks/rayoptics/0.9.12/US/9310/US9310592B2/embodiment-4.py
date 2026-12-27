"""US9310592B2/embodiment-4: zoom lens, 27 elements, 17.5 to 118.91 mm, f/2.8 to 3.36. RayOptics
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
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d33
    1: (17.5, 2.8, 17.0, 2.02, 47.42, 6.67, 10.01),
    2: (50.16, 2.79, None, 41.12, 12.01, 8.61, 4.37),
    3: (118.91, 3.36, None, 59.95, 4.49, 0.81, 0.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (4.94774, 1.63648e-07, -8.59936e-12, -2.11218e-15, -7.22054e-19, -4.44198e-22),
    8: (-2.4347, 2.38022e-07, -2.7991e-11, 2.48574e-14, -2.40771e-17, 6.24794e-21),
}  # fmt: skip


def rows(d18, d26, d29, d33):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (163.934, 2.8, (1.7725, 49.6)),  # 1
        (44.357, 35.43, None),
        (-74.618, 2.2, (1.7725, 49.6)),
        (887.034, 0.2, None),
        (165.38, 5.49, (1.95906, 17.5)),  # 5
        (2707.548, 2.0, None),
        (189.079, 11.31, (1.60311, 60.6)),
        (-130.305, 5.65, None),
        (-313.808, 7.59, (1.497, 81.5)),
        (-94.201, 2.0, (1.84666, 23.8)),  # 10
        (-128.244, 0.2, None),
        (103.683, 2.0, (1.84666, 23.8)),
        (57.648, 14.41, (1.43875, 94.9)),
        (25974.572, 0.2, None),
        (357.371, 8.06, (1.497, 81.5)),  # 15
        (-132.098, 0.2, None),
        (115.35, 6.58, (1.7725, 49.6)),
        (2477.781, d18, None),
        (47.911, 1.2, (2.001, 29.1)),
        (23.02, 6.4, None),  # 20
        (-77.738, 0.9, (1.72916, 54.7)),
        (48.075, 1.65, None),
        (38.03, 5.86, (1.78472, 25.7)),
        (-53.202, 0.7, None),
        (-39.87, 0.9, (1.83481, 42.7)),  # 25
        (850.377, d26, None),
        (-31.703, 0.9, (1.72916, 54.7)),
        (141.854, 2.45, (1.92286, 18.9)),
        (-468.181, d29, None),
        (3711.178, 4.89, (1.6968, 55.5)),  # 30
        (-58.164, 0.15, None),
        (249.761, 4.03, (1.58913, 61.1)),
        (-119.29, d33, None),
        (0.0, 1.46, None),  # 34: stop
        (344.213, 5.92, (1.48749, 70.2)),  # 35
        (-40.823, 1.2, (2.00069, 25.5)),
        (-89.075, 0.42, None),
        (45.95, 5.17, (1.58913, 61.1)),
        (396.671, 30.97, None),
        (69.997, 0.8, (2.00069, 25.5)),  # 40
        (24.686, 5.55, (1.48749, 70.2)),
        (-83.696, 2.37, None),
        (25.291, 4.43, (1.92286, 18.9)),
        (-288.786, 0.8, (2.001, 29.1)),
        (25.778, 2.41, None),  # 45
        (46.632, 4.26, (1.497, 81.5)),
        (-38.567, 0.8, (2.001, 29.1)),
        (-928.49, 46.01, None),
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
