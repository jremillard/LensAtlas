"""US8004585B2/embodiment-7: zoom lens, 16 elements, 14.48 to 144.994 mm, f/4.11 to 6.29. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d22, d31
    1: (14.4802, 4.10714, 40.335, 0.3, 5.0309, 20.1091, 6.9627, 16.867624),
    2: (47.0012, 6.08617, None, 28.6184, 4.6988, 8.5806, 3.2088, 34.716186),
    3: (144.9939, 6.2929, None, 53.5827, 7.5, 2.0, 2.0, 47.673194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, -2.54373e-05, -4.36871e-09, -1.59208e-09, 0.0),
    25: (0.0, 5.90621e-05, 1.10756e-07, -7.79429e-09, 8.72488e-11),
    28: (0.0, 2.57689e-05, 8.95676e-08, 8.00095e-10, 2.23671e-11),
}  # fmt: skip


def rows(d5, d11, d15, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.1826, 1.2, (1.84666, 23.8)),  # 1
        (59.2204, 5.6462, (1.497, 81.6)),
        (623.988, 0.2, None),
        (64.7463, 4.1106, (1.72916, 54.7)),
        (257.0463, d5, None),  # 5
        (44.954, 1.0, (1.883, 40.8)),
        (14.8947, 6.1171, None),
        (-65.215, 0.8, (1.83481, 42.7)),
        (79.2734, 0.3, None),
        (27.3766, 2.6615, (1.92286, 18.9)),  # 10
        (975.1522, d11, None),
        (-25.9902, 0.7, (1.83481, 42.7)),
        (25.7282, 0.3, None),
        (24.6435, 1.5896, (1.84666, 23.8)),
        (83.0174, d15, None),  # 15
        (0.0, 1.17, None),  # 16: stop
        (27.0909, 1.7434, (1.62299, 58.1)),
        (-241.4876, 0.3, None),
        (12.9358, 1.9384, (1.48749, 70.4)),
        (33.4651, 0.3, None),  # 20
        (28.9495, 0.7, (1.834, 37.3)),
        (14.5137, d22, None),
        (13.4695, 3.8284, (1.84666, 23.8)),
        (8.754, 3.6716, (1.5176, 63.5)),
        (-42.5494, 1.0, None),  # 25
        (-113.2454, 0.7, (1.84666, 23.8)),
        (37.3111, 5.9616, None),
        (27.6141, 4.0048, (1.68893, 31.1)),
        (-18.3735, 1.6542, None),
        (-12.3547, 0.7, (1.83481, 42.7)),  # 30
        (-66.8877, d31, None),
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
