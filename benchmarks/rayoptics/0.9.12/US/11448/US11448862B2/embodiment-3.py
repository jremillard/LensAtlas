"""US11448862B2/embodiment-3: zoom lens, 17 elements, 72.13 to 194.06 mm, f/2.89 to 2.91. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17, d25, d27, d31
    1: (72.13, 2.89, 16.7, 1.5, 10.41, 9.57, 9.69, 13.8, 17.06, 15.86),
    2: (100.0, 2.89, 12.21, 26.97, 9.24, 12.46, 6.8, 10.49, 16.73, 20.68),
    3: (194.06, 2.91, 6.36, 59.94, 2.9, 18.11, 1.15, 1.21, 21.22, 31.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -1.09244e-06, 1.04634e-09, 2.02132e-13, 0.0, 0.0),
    30: (0.0, 1.0914e-05, 1.43304e-08, -2.5459e-11, 1.38882e-13, -1.1676e-16),
}  # fmt: skip


def rows(d5, d11, d14, d17, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.618, 7.7, (1.497, 81.5)),  # 1
        (581.439, 0.2, None),
        (107.681, 2.4, (1.6134, 44.3)),
        (51.46, 12.7, (1.43875, 94.7)),
        (0.0, d5, None),  # 5
        (0.0, 3.67, None),
        (-617.95, 1.45, (1.59282, 68.6)),
        (66.515, 3.79, None),
        (-81.698, 1.3, (1.76385, 48.5)),
        (42.75, 4.4, (1.85478, 24.8)),  # 10
        (285.171, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (52.335, 7.05, (1.497, 81.5)),
        (-87.607, d14, None),
        (-34.35, 1.2, (1.5927, 35.3)),  # 15
        (51.821, 5.0, (1.72825, 28.5)),
        (-93.944, d17, None),
        (126.864, 1.35, (2.0509, 26.9)),
        (45.374, 6.25, (1.497, 81.5)),
        (-64.472, 0.15, None),  # 20
        (114.577, 5.8, (1.497, 81.5)),
        (-44.904, 1.35, (2.0509, 26.9)),
        (-77.708, 0.15, None),
        (61.735, 4.45, (1.90043, 37.4)),
        (-412.192, d25, None),  # 25
        (159.922, 1.2, (1.618, 63.4)),
        (27.965, d27, None),
        (-113.431, 3.2, (1.85478, 24.8)),
        (-46.333, 6.54, None),
        (-23.301, 1.9, (1.58313, 59.4)),  # 30
        (-70.381, d31, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
