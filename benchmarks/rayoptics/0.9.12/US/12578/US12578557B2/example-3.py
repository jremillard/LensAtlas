"""US12578557B2/example-3: zoom lens, 23 elements, 24.72 to 116.37 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d15, d27, d32, d36, d39
    1: (24.72, 2.91, 37.12, 0.9, 38.94, 22.77, 8.95, 3.41, 14.49, 0.8),
    2: (39.97, 2.91, None, 9.49, 30.35, 12.22, 6.28, 1.62, 18.45, 11.86),
    3: (116.37, 2.91, None, 38.99, 0.85, 1.5, 2.34, 4.5, 28.45, 13.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -1.56777e-06, -2.16556e-09, 6.57664e-12, -1.33254e-14, 1.71769e-17),
    28: (0.0, -5.98706e-06, 4.16976e-09, -1.36129e-11, 2.95803e-14, -2.54789e-17),
    37: (0.0, -2.64638e-06, 2.34537e-09, -3.38245e-11, 9.90165e-14, -1.71434e-16),
}  # fmt: skip


def rows(d5, d14, d15, d27, d32, d36, d39):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (304.0, 2.2, (1.84666, 23.8)),  # 1
        (92.955, 9.24, (1.497, 81.5)),
        (-371.952, 0.15, None),
        (76.828, 5.61, (1.83481, 42.7)),
        (364.502, d5, None),  # 5
        (421.524, 1.4, (1.883, 40.8)),
        (30.091, 7.99, None),
        (-159.885, 1.0, (1.497, 81.5)),
        (51.475, 0.08, None),
        (43.008, 3.06, (2.0509, 26.9)),  # 10
        (67.114, 6.21, None),
        (-38.079, 1.1, (1.497, 81.5)),
        (327.741, 4.59, (1.85478, 24.8)),
        (-81.468, d14, None),
        (0.0, d15, None),  # 15: stop
        (54.786, 3.49, (1.92286, 18.9)),
        (177.454, 8.45, None),
        (30.263, 1.5, (2.00069, 25.5)),
        (22.637, 10.55, (1.497, 81.5)),
        (-147.905, 0.13, None),  # 20
        (-282.889, 1.4, (1.8081, 22.8)),
        (58.671, 1.5, None),
        (56.597, 0.05, (1.59022, 30.1)),
        (52.518, 5.69, (1.497, 81.5)),
        (-75.427, 2.44, None),  # 25
        (-47.713, 1.3, (1.8081, 22.8)),
        (159.626, d27, None),
        (84.668, 0.07, (1.59022, 30.1)),
        (106.19, 5.61, (1.497, 81.5)),
        (-99.01, 0.15, None),  # 30
        (84.097, 7.77, (1.90043, 37.4)),
        (-75.592, d32, None),
        (293.202, 3.43, (1.98612, 16.5)),
        (-121.711, 0.15, None),
        (-172.611, 1.1, (1.90043, 37.4)),  # 35
        (43.474, d36, None),
        (-30.478, 0.45, (1.59022, 30.1)),
        (-27.469, 1.6, (1.72916, 54.7)),
        (-70.075, d39, None),
        (65.669, 5.25, (1.72916, 54.7)),  # 40
        (0.0, 13.5, None),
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
