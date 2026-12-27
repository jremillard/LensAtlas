"""US9500840B2/embodiment-3: zoom lens, 13 elements, 4.813 to 16.991 mm, f/1.46 to 2.42. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d4, d10, d21, d23, d27
    1: (4.8132, 1.46489, 42.3418, 0.3, 26.617, 2.9317, 4.0198, 0.637512),
    2: (9.0093, 1.8133, None, 8.5486, 10.1991, 6.6245, 4.6754, 0.65786),
    3: (16.9908, 2.41774, None, 17.737, 1.0506, 13.9421, 5.0221, 0.659033),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    5: (0.0, 1.12471e-05, -1.1864e-06, 2.02692e-08, -1.53299e-10, 4.37655e-13, 0.0, 0.0),
    6: (-0.16215, -4.88957e-05, -1.03058e-06, -3.03384e-08, 8.58848e-10, -8.15647e-12, 0.0, 0.0),
    11: (-0.127096, -5.99562e-05, 9.72357e-07, -4.93861e-08, 1.39167e-09, -8.3833e-12, 0.0, 0.0),
    12: (0.0, 5.32003e-06, 1.3431e-06, -3.72681e-08, 5.05101e-10, 7.28522e-12, 0.0, 0.0),
    20: (0.0, -2.36783e-04, 8.37421e-07, -4.47292e-07, 2.23025e-08, -1.12105e-09, 4.05464e-12, 0.0),
    21: (0.0, 4.41863e-05, -2.62991e-06, 3.60176e-07, -5.77158e-08, 2.58031e-09, -5.70568e-11, 0.0),
    22: (0.0, -3.45115e-04, 4.91855e-05, -3.8036e-06, 1.74204e-07, -3.09735e-09, -1.47484e-11, 1.00919e-12),
    23: (0.0, -4.74415e-04, 5.7642e-05, -4.11246e-06, 1.81982e-07, -3.07864e-09, -1.84697e-11, 1.1006e-12),
    24: (0.0, -9.33898e-04, 5.84471e-05, -1.79631e-06, 3.72635e-08, -4.1628e-10, -2.44329e-17, -1.81071e-19),
}  # fmt: skip


def rows(d4, d10, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (87.2837, 2.0, (1.83481, 42.7)),  # 1
        (0.0, 2.0, None),
        (-57.6978, 1.0, (2.00272, 19.3)),
        (-57.6978, d4, None),
        (193.0942, 1.0, (1.805, 41)),  # 5
        (8.8004, 5.57, None),
        (-27.6173, 0.45, (1.59282, 68.6)),
        (67.921, 0.15, None),
        (24.5481, 1.8, (2.00272, 19.3)),
        (143.9536, d10, None),  # 10
        (12.2776, 2.575, (1.60602, 57.4)),
        (-113.0039, 1.0, None),
        (9.3553, 2.615, (1.7725, 49.6)),
        (57.058, 0.01, (1.56732, 42.8)),
        (57.058, 0.3, (1.74077, 27.8)),  # 15
        (6.5315, 2.86, None),
        (0.0, 1.7, None),  # 17: stop
        (-11.5734, 0.4, (1.75211, 25)),
        (-33.4589, 0.15, None),
        (18.0252, 2.51, (1.55189, 71.5)),  # 20
        (-10.4029, d21, None),
        (14.2585, 1.4, (1.6345, 23.9)),
        (59.4893, d23, None),
        (-27.014, 0.6, (1.6345, 23.9)),
        (-502.0562, 0.4, None),  # 25
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d27, None),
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
