"""US11061212B2/embodiment-4: zoom lens, 28 elements, 4.49 to 65 mm, f/1.9 to 2.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32
    1: (4.49, 1.9, 50.77, 0.62, 39.56, 14.44),
    2: (12.36, 1.9, 23.98, 27.62, 9.86, 17.15),
    3: (65.0, 2.8, 4.84, 47.64, 6.16, 0.82),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-1.04833, 1.442e-07, -1.20215e-07, 1.526e-09, -5.38123e-11, 1.692e-12, 2.28021e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d29, d32):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.339, 2.5, (1.61, 66.6)),  # 1
        (33.71, 20.24, None),
        (167.697, 1.8, (1.816, 46.6)),
        (39.356, 18.5, None),
        (-62.867, 1.7, (1.95375, 32.3)),  # 5
        (-699.551, 0.2, None),
        (239.408, 10.45, (1.78472, 25.7)),
        (-70.107, 0.64, None),
        (-95.928, 3.84, (1.59522, 67.7)),
        (-65.395, 5.16, None),  # 10
        (-241.588, 12.09, (1.43875, 94.9)),
        (-45.461, 1.65, (1.85478, 24.8)),
        (-58.659, 0.84, None),
        (131.538, 1.65, (1.83403, 37.2)),
        (59.692, 21.95, (1.43875, 94.9)),  # 15
        (-55.214, 0.2, None),
        (81.945, 3.85, (1.43387, 95.1)),
        (165.152, 0.2, None),
        (41.86, 6.59, (1.43875, 94.9)),
        (82.895, d20, None),  # 20
        (36.822, 0.8, (1.95375, 32.3)),
        (14.104, 3.34, None),
        (93.04, 0.8, (1.883, 40.8)),
        (33.798, 2.59, None),
        (-92.124, 3.64, (1.80518, 25.4)),  # 25
        (-12.428, 0.85, (1.883, 40.8)),
        (182.558, 1.85, None),
        (34.863, 2.3, (1.64769, 33.8)),
        (-188.485, d29, None),
        (-23.743, 0.8, (1.734, 51.5)),  # 30
        (55.933, 1.85, (1.8081, 22.8)),
        (-134.659, d32, None),
        (0.0, 1.3, None),  # 33: stop
        (-4874.468, 2.8, (1.67003, 47.2)),
        (-53.366, 0.16, None),  # 35
        (295.494, 2.45, (1.62041, 60.3)),
        (-176.776, 0.16, None),
        (171.554, 6.18, (1.51633, 64.1)),
        (-30.185, 1.0, (1.883, 40.8)),
        (-66.14, 28.0, None),  # 40
        (54.888, 6.46, (1.56732, 42.8)),
        (-58.387, 2.03, None),
        (-190.825, 1.0, (1.883, 40.8)),
        (22.773, 8.7, (1.48749, 70.2)),
        (-107.226, 0.36, None),  # 45
        (113.822, 8.87, (1.497, 81.5)),
        (-21.02, 1.0, (1.883, 40.8)),
        (-72.927, 0.29, None),
        (91.482, 8.67, (1.497, 81.5)),
        (-32.077, 4.16, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 4.95, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
