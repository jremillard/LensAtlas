"""US9182575B2/embodiment-9: zoom lens, 9 elements, 4.55 to 21.507 mm, f/2.26 to 5.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5498, 2.26419, 41.9033, 13.136, 3.5311, 3.555, 0.384463),
    2: (10.2364, 3.48945, None, 4.1603, 10.683, 3.1597, 0.364671),
    3: (21.5074, 5.90718, None, 0.3, 23.7691, 2.8168, 0.321988),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.78655e-04, 1.7885e-05, -3.97728e-07, -1.54273e-09, 1.76094e-10, -1.8717e-12, 0.0),
    2: (-3.7973, 3.0328e-03, -1.51755e-04, 1.07402e-05, -4.5107e-07, 8.93059e-09, -1.72068e-11, -1.39873e-12),
    5: (0.0, -5.25998e-04, -2.96663e-05, 4.2146e-07, 1.28255e-07, -2.65635e-08, 8.48687e-10, 0.0),
    14: (0.0, 6.43797e-04, -1.59684e-04, 1.78702e-05, -1.01388e-06, 2.02058e-08, 0.0, 0.0),
    15: (0.0, 1.00911e-03, -1.8149e-04, 1.93687e-05, -1.05735e-06, 2.05281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1695.369, 0.1, (1.772, 50)),  # 1
        (5.0, 2.02, None),
        (8.67, 0.787, (1.99537, 20.7)),
        (14.488, d4, None),
        (4.692, 1.223, (1.80434, 40.8)),  # 5
        (19.359, 0.15, None),
        (6.133, 0.976, (1.72, 50.3)),
        (61.32, 0.01, (1.56732, 42.8)),
        (61.32, 0.3, (1.84666, 23.8)),
        (3.368, 0.798, None),  # 10
        (24.075, 0.558, (1.834, 37.3)),
        (-26.221, 0.488, None),
        (0.0, d13, None),  # 13: stop
        (42.121, 1.014, (1.51835, 70.3)),
        (-14.33, d15, None),  # 15
        (25.046, 0.5, (1.5168, 64.2)),
        (43.184, 0.4, None),
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, d19, None),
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
