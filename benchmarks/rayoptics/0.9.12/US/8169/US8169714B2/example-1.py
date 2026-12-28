"""US8169714B2/example-1: zoom lens, 11 elements, 10.2 to 19.6 mm, f/4.08 to 5.77. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d20
    1: (10.2, 4.08, 49.95, 20.494, 21.136),
    2: (19.6, 5.77, 29.25, 1.5, 34.866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (328.22, 3.896e-05, -2.457e-07, 8.354e-10, -1.221e-12, 0.0),
    2: (-0.69, -3.169e-05, 1.95e-07, -1.062e-08, 7.114e-11, -3.377e-13),
    4: (0.0, 8.043e-05, 3.713e-07, -4.692e-10, 2.478e-11, 0.0),
    19: (0.0, -8.389e-05, 4.703e-07, -3.63e-09, 1.783e-11, 0.0),
    20: (-0.863, -1.149e-05, -1.448e-07, 3.639e-09, -2.567e-11, 0.0),
}  # fmt: skip


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (285.432, 2.5, (1.8061, 40.92)),  # 1
        (9.344, 6.995, None),
        (-30.289, 1.9, (1.5831, 59.38)),
        (146.911, 1.0, None),
        (21.72, 3.405, (1.8052, 25.42)),  # 5
        (198.439, d6, None),
        (223.185, 1.94, (1.55, 50)),
        (-40.508, 3.764, None),
        (0.0, 1.0, None),  # 9: stop
        (15.538, 2.186, (1.7787, 41.84)),  # 10
        (1391.478, 0.2, None),
        (149.497, 4.062, (1.4875, 70.23)),
        (-29.117, 0.9, (1.9037, 31.32)),
        (14.259, 5.564, (1.497, 81.54)),
        (-21.672, 0.2, None),  # 15
        (-69.876, 3.536, (1.6129, 37)),
        (-10.084, 1.1, (1.883, 40.76)),
        (25.64, 0.364, None),
        (21.011, 5.2, (1.5825, 59.32)),
        (-14.814, d20, None),  # 20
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
