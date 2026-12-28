"""US7755844B2/embodiment-4: zoom lens, 16 elements, 10.51 to 107.09 mm, f/2.86 to 6.1. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d36
    1: (10.51, 2.86, 40.36, 1.3, 18.9706, 5.3129, 2.5, 0.498303),
    2: (27.067, 4.16, 16.955, 11.9021, 8.6536, 3.0414, 18.6074, 0.489598),
    3: (70.0, 5.52, 6.73, 26.8722, 3.5985, 1.8111, 34.4947, 0.473976),
    4: (107.09, 6.1, 4.435, 32.1472, 1.3, 1.2, 41.0863, 0.464496),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.3659, -5.0025e-05, -5.374e-07, 1.1498e-09, -6.4741e-11),
    21: (-0.5228, -1.0474e-04, -1.2084e-06, 6.644e-09, -1.569e-10),
    23: (0.6429, 1.397e-04, 3.5688e-07, -5.8207e-09, 4.5546e-11),
}  # fmt: skip


def rows(d5, d13, d21, d26, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.3517, 1.2, (1.84666, 23.78)),  # 1
        (38.69, 4.54, (1.497, 81.54)),
        (-760.8752, 0.5, None),
        (51.328, 3.0, (1.6485, 53.03)),
        (266.1629, d5, None),  # 5
        (400.0, 1.0, (1.80139, 45.45)),
        (11.9226, 3.41, None),
        (-38.0034, 0.85, (1.7725, 49.6)),
        (20.9591, 0.1, None),
        (20.417, 3.13, (1.8081, 22.76)),  # 10
        (-31.7846, 0.45, None),
        (-23.2098, 0.85, (1.755, 52.32)),
        (1078.0804, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (16.9245, 2.4, (1.618, 63.33)),  # 15
        (-35.2984, 0.1, None),
        (27.5533, 2.44, (1.497, 81.54)),
        (-16.6265, 0.8, (1.883, 40.76)),
        (83.0049, 1.75, None),
        (-9.3778, 0.92, (1.80139, 45.45)),  # 20
        (-12.5377, d21, None),
        (27.2733, 2.7, (1.618, 63.33)),
        (-18.2166, 0.5, None),
        (18.6734, 3.09, (1.603, 65.44)),
        (-18.8139, 1.13, (1.7725, 49.6)),  # 25
        (13.0861, d26, None),
        (28.7681, 2.8, (1.497, 81.54)),
        (-216.4083, 1.45, None),
        (-72.3074, 0.85, (1.713, 53.86)),
        (400.0, 7.83, None),  # 30
        (0.0, 1.0, (1.5168, 64.12)),
        (0.0, 1.5, None),
        (0.0, 1.87, (1.5168, 64.12)),
        (0.0, 0.4, None),
        (0.0, 0.7, (1.5168, 64.12)),  # 35
        (0.0, d36, None),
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
