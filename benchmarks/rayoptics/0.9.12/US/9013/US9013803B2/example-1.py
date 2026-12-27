"""US9013803B2/example-1: zoom lens, 11 elements, 3.97 to 76.12 mm, f/2.81 to 6.97. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d12, d20, d22, d24
    1: (3.97, 2.81, 37.965, 0.25, 13.41, 1.6, 2.38, 2.96),
    2: (17.37, 4.98, None, 8.51, 5.29, 3.976, 9.184, 1.9),
    3: (76.12, 6.97, None, 15.7, 0.5, 4.53, 14.82, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.31603e-05, -2.09934e-07, -1.24908e-10, 0.0),
    4: (0.0, 2.459e-05, -6.3e-08, 1.5875e-09, 0.0),
    9: (0.0, 9.64865e-04, -6.08359e-05, 1.94676e-06, 0.0),
    10: (0.0, 3.12555e-04, -6.48811e-05, 2.30921e-06, 0.0),
    14: (0.0, -3.47077e-04, 6.54444e-06, -8.33188e-07, 0.0),
    15: (0.0, 1.17143e-03, -3.01009e-05, 2.20031e-07, 0.0),
    19: (0.0, 2.1438e-03, 8.24279e-06, -5.84568e-06, 0.0),
    20: (0.0, 2.96958e-04, 8.26585e-05, -8.63939e-06, 0.0),
    23: (0.0, -1.07467e-03, 1.65913e-05, 9.1595e-07, -1.93203e-08),
    24: (0.0, 3.23225e-04, 2.02201e-05, 4.39475e-07, 0.0),
}  # fmt: skip


def rows(d4, d12, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.303, 0.5, (1.84666, 23.78)),  # 1
        (15.054, 0.1, None),
        (11.627, 3.72, (1.43875, 94.93)),
        (-44.812, d4, None),
        (-70.538, 0.4, (1.883, 40.8)),  # 5
        (5.656, 1.71, None),
        (0.0, 6.7, (2.001, 29.13)),
        (0.0, 0.49, None),
        (-13.724, 0.5, (1.53071, 55.69)),
        (9.583, 0.37, None),  # 10
        (14.974, 1.3, (1.94595, 17.98)),
        (0.0, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.18, 2.13, (1.6779, 54.89)),
        (-16.083, 0.1, None),  # 15
        (9.977, 1.68, (1.59282, 68.63)),
        (-8.0, 0.4, (1.91082, 35.25)),
        (3.586, 0.39, None),
        (4.992, 1.69, (1.53071, 55.69)),
        (-14.186, d20, None),  # 20
        (-18.869, 0.4, (1.51742, 52.43)),
        (9.224, d22, None),
        (-166.85, 2.34, (1.53071, 55.69)),
        (-6.251, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
