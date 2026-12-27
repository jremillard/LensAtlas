"""US10018814B2/example-1: zoom lens, 20 elements, 24.7 to 82.45 mm, f/2.88 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d35
    1: (24.7, 2.88, 41.2, 1.5, 23.482, 9.245, 2.0, 25.126),
    2: (49.5, 3.61, None, 14.321, 6.878, 7.876, 8.505, 34.23),
    3: (82.45, 4.12, None, 30.131, 1.5, 9.245, 8.562, 43.854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.00626e-05, -2.34691e-08, 4.64513e-11, -8.81427e-14, 1.221e-16),
    14: (0.0, -5.05678e-06, -8.17158e-09, -3.38974e-11, 0.0, 0.0),
    15: (0.0, -8.97022e-06, -1.67376e-09, -7.29023e-12, 0.0, 0.0),
    31: (0.0, 1.1215e-06, -1.21533e-08, 6.82916e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (381.35819, 2.0, (1.92286, 20.9)),  # 1
        (118.42462, 5.839, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (51.34579, 5.946, (1.755, 52.3)),
        (140.29515, d5, None),  # 5
        (153.53752, 0.1, (1.56093, 36.6)),
        (100.88513, 1.25, (1.83481, 42.7)),
        (15.12764, 9.324, None),
        (-29.69865, 1.0, (1.804, 46.6)),
        (-197.12774, 0.1, None),  # 10
        (127.34178, 5.891, (1.80809, 22.7)),
        (-24.40815, 0.725, None),
        (-21.03104, 1.2, (1.88202, 37.2)),
        (-47.84526, d14, None),
        (104.68107, 2.068, (1.72903, 54)),  # 15
        (-238.15028, 1.0, None),
        (0.0, 1.0, None),  # 17: stop
        (33.71098, 1.0, (1.71999, 50.3)),
        (21.08311, 5.564, (1.49782, 82.6)),
        (-287.3208, 0.1, None),  # 20
        (44.42896, 4.104, (1.48749, 70.3)),
        (-74.98744, 0.1, None),
        (93.37205, 4.53, (1.95, 29.4)),
        (-30.50479, 1.0, (1.79504, 28.7)),
        (21.31099, d25, None),  # 25
        (42.79038, 5.914, (1.58313, 59.4)),
        (-19.56656, 1.0, (1.79504, 28.7)),
        (-36.93977, d28, None),
        (-157.49872, 3.569, (1.84666, 23.8)),
        (-23.26034, 1.0, (1.76802, 49.2)),  # 30
        (33.47331, 3.639, None),
        (32.59617, 9.754, (1.49782, 82.6)),
        (-21.57307, 1.578, None),
        (-20.70024, 1.35, (1.90366, 31.3)),
        (-59.06966, d35, None),  # 35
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
