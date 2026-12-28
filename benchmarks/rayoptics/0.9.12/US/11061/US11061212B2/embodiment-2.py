"""US11061212B2/embodiment-2: zoom lens, 28 elements, 4.49 to 65 mm, f/1.9 to 2.8. RayOptics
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
    1: (4.49, 1.9, 50.74, 0.61, 39.27, 14.41),
    2: (12.62, 1.9, 23.55, 27.61, 9.54, 17.14),
    3: (65.0, 2.8, 4.84, 46.84, 6.68, 0.78),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    10: (-1.08206, 1.442e-07, -1.76917e-07, 1.526e-09, -3.93439e-11, 1.692e-12, 1.963e-14, 7.685e-17, -8.064e-18, 6.959e-19, -4.864e-20),
}  # fmt: skip


def rows(d20, d29, d32):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.298, 2.5, (1.5941, 60.5)),  # 1
        (32.684, 21.16, None),
        (217.239, 1.8, (1.65, 65.5)),
        (37.107, 18.24, None),
        (-64.13, 1.7, (1.95375, 32.3)),  # 5
        (-16624.943, 0.2, None),
        (208.416, 9.19, (1.78472, 25.7)),
        (-80.825, 0.7, None),
        (-101.289, 4.87, (1.59522, 67.7)),
        (-57.936, 3.88, None),  # 10
        (-175.243, 11.75, (1.43875, 94.9)),
        (-43.87, 1.65, (1.85478, 24.8)),
        (-54.893, 0.17, None),
        (124.137, 1.65, (1.83403, 37.2)),
        (57.512, 22.72, (1.43875, 94.9)),  # 15
        (-53.206, 0.2, None),
        (88.658, 3.64, (1.43387, 95.1)),
        (177.37, 0.2, None),
        (39.542, 6.56, (1.43875, 94.9)),
        (73.348, d20, None),  # 20
        (34.464, 0.8, (1.95375, 32.3)),
        (13.516, 3.44, None),
        (96.224, 0.8, (1.883, 40.8)),
        (33.727, 2.62, None),
        (-78.981, 3.46, (1.80518, 25.4)),  # 25
        (-12.43, 0.85, (1.883, 40.8)),
        (174.647, 1.61, None),
        (34.352, 2.4, (1.64769, 33.8)),
        (-127.54, d29, None),
        (-23.616, 0.8, (1.734, 51.5)),  # 30
        (55.197, 1.86, (1.8081, 22.8)),
        (-127.729, d32, None),
        (0.0, 1.31, None),  # 33: stop
        (-1888.387, 2.73, (1.67003, 47.2)),
        (-54.601, 0.16, None),  # 35
        (859.7, 2.01, (1.62041, 60.3)),
        (-125.138, 0.16, None),
        (151.841, 6.33, (1.51633, 64.1)),
        (-29.569, 1.0, (1.883, 40.8)),
        (-64.18, 28.0, None),  # 40
        (57.163, 6.45, (1.56732, 42.8)),
        (-56.521, 2.03, None),
        (-177.736, 1.0, (1.883, 40.8)),
        (22.697, 8.78, (1.48749, 70.2)),
        (-95.714, 0.36, None),  # 45
        (121.296, 8.8, (1.497, 81.5)),
        (-21.254, 1.0, (1.883, 40.8)),
        (-73.398, 0.29, None),
        (92.324, 8.67, (1.497, 81.5)),
        (-32.125, 4.16, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 4.97, None),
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
