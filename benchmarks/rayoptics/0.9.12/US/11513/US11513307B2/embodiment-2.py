"""US11513307B2/embodiment-2: zoom lens, 16 elements, 13.31 to 17.29 mm, f/2.57 to 2.6. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d11, d13, d15, d16, d19, d22, d27
    1: (13.31, 2.57, 45.5, 79.56, 4.98, 19.11, 12.89, 2.5, 3.01, 2.0),
    2: (15.45, 2.6, 41.23, 60.0, 11.93, 25.81, 9.39, 2.54, 3.48, 10.91),
    3: (17.29, 2.6, 38.07, 42.94, 20.62, 32.01, 3.87, 4.57, 2.2, 17.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.45572e-06, -1.02519e-09, 5.16476e-13, -1.44875e-16, 2.07693e-20),
    3: (0.0, -3.54628e-06, 1.89251e-09, -2.53514e-12, 2.5244e-15, -9.46913e-19),
}  # fmt: skip


def rows(d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (330.256, 5.0, (1.6516, 58.5)),  # 1
        (55.262, 27.84, None),
        (84.396, 3.0, (1.83481, 42.7)),
        (36.392, 15.53, None),
        (-58.066, 2.0, (1.43875, 94.7)),  # 5
        (49.389, 14.43, None),
        (-112.104, 2.0, (1.7725, 49.6)),
        (554.177, 4.0, None),
        (95.914, 2.3, (1.92286, 20.9)),
        (59.911, 11.71, (1.60342, 38)),  # 10
        (-52.551, d11, None),
        (71.75, 2.75, (1.58913, 61.1)),
        (139.42, d13, None),
        (82.451, 2.78, (1.80518, 25.5)),
        (727.084, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (97.753, 3.33, (1.51633, 64.1)),
        (-56.305, 1.3, (1.90366, 31.3)),
        (-110.664, d19, None),
        (-161.174, 1.2, (1.90366, 31.3)),  # 20
        (29.682, 4.9, (1.51633, 64.1)),
        (-53.464, d22, None),
        (-26.413, 1.3, (1.90366, 31.3)),
        (86.88, 4.7, (1.51633, 64.1)),
        (-40.873, 1.0, None),  # 25
        (195.67, 9.13, (1.497, 81.5)),
        (-31.111, d27, None),
        (101.853, 4.34, (1.8081, 22.8)),
        (-167.363, 5.0, None),
        (0.0, 37.0, (1.51633, 64.1)),  # 30
        (0.0, 4.0, None),
        (0.0, 19.5, (1.80518, 25.4)),
        (0.0, 5.8, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
