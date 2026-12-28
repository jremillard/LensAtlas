"""US7589910B2/embodiment-2: zoom lens, 11 elements, 5.2 to 14.99 mm, f/2.64 to 4.59. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.2, 2.64, 43.27, 21.394, 3.67, 3.942, 0.600188),
    2: (8.83, 4.0, None, 7.964, 7.459, 4.803, 0.600464),
    3: (14.99, 4.59, 17.51, 1.817, 17.706, 2.819, 0.599577),
}

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0, -1.32978e-04, -7.12156e-07, -5.44124e-09, -1.64121e-10, -3.45408e-12, 2.29505e-14, 9.05635e-16, -1.23794e-17),
    9: (0.0, -1.04029e-04, -2.77447e-07, -6.56948e-08, 1.04196e-09, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 1.48398e-04, 1.72916e-05, -3.99171e-06, 1.80296e-07, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, 7.02797e-05, -7.99511e-06, 1.94122e-07, -2.22699e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.933, 1.6, (1.7331, 48.89)),  # 1
        (9.257, 4.18, None),
        (-120.099, 1.2, (1.7725, 49.6)),
        (11.127, 3.62, None),
        (19.306, 3.69, (1.801, 34.97)),  # 5
        (-32.934, 1.0, (1.757, 47.82)),
        (336.795, d7, None),
        (0.0, 1.0, None),  # 8: stop
        (7.961, 1.68, (1.7725, 49.6)),
        (27.338, 0.65, None),  # 10
        (8.555, 1.36, (1.7432, 49.34)),
        (15.735, 0.7, (1.801, 34.97)),
        (4.0, 2.19, (1.48749, 70.24)),
        (6.098, 0.35, None),
        (10.495, 0.61, (1.69895, 30.13)),  # 15
        (6.28, 1.84, (1.43875, 94.94)),
        (-75.82, d17, None),
        (12.809, 2.5, (1.43875, 94.94)),
        (-282.974, d19, None),
        (0.0, 1.24, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
