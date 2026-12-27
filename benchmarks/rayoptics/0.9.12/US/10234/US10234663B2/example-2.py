"""US10234663B2/example-2: zoom lens, 19 elements, 9.27 to 130.952 mm, f/4.12 to 5.81. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d16, d28, d31
    1: (9.27006, 4.12, 42.67385, 2.1, 23.62886, 2.4061, 3.89404, 1.5, 13.93882),
    2: (60.50093, 5.77, None, 37.01608, 5.00952, 3.40014, 2.9, 16.70292, 26.921823),
    3: (130.95187, 5.81, None, 47.51778, 2.2, 1.8, 4.50014, 20.53836, 28.938088),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-10.0, 3.41888e-05, -2.73054e-08, -3.06893e-09, 3.86737e-11, -1.6923e-13),
    28: (0.0, -6.20378e-05, -2.88775e-07, 3.11023e-09, -4.32584e-11, 0.0),
    31: (0.0, 2.66064e-05, 1.04446e-07, -5.78528e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d16, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.5341, 1.635, (1.95, 29.37)),  # 1
        (42.4212, 8.4111, (1.49782, 82.57)),
        (-315.7583, 0.1, None),
        (44.6738, 4.8257, (1.83481, 42.73)),
        (329.2991, d5, None),  # 5
        (500.0, 1.0, (1.851348, 40.1)),
        (9.1215, 4.1187, None),
        (-36.3703, 1.0, (1.90366, 31.27)),
        (36.831, 0.5585, None),
        (20.9196, 4.4577, (1.80809, 22.74)),  # 10
        (-11.3592, 1.0, (1.883, 40.66)),
        (231.482, d12, None),
        (0.0, d13, None),  # 13: stop
        (27.6206, 1.0, (1.883, 40.66)),
        (13.6993, 3.2013, (1.59319, 67.9)),  # 15
        (-42.3833, d16, None),
        (13.2112, 9.505, (1.717, 47.97)),
        (-49.0716, 1.0, (1.883, 40.66)),
        (11.5987, 2.0, None),
        (23.551, 3.3277, (1.5168, 63.88)),  # 20
        (-10.5463, 1.0, (1.85026, 32.35)),
        (-17.4426, 1.5, None),
        (-39.5142, 1.0, (1.95, 29.37)),
        (14.3546, 3.3123, (1.6727, 32.18)),
        (-31.7031, 1.0351, None),  # 25
        (20.4892, 5.4304, (1.58144, 40.98)),
        (-9.0024, 1.0, (1.820798, 42.71)),
        (-40.3228, d28, None),
        (-59.5141, 1.1354, (1.49782, 82.57)),
        (-26.1606, 1.0, (1.83441, 37.28)),  # 30
        (-50.8846, d31, None),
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
