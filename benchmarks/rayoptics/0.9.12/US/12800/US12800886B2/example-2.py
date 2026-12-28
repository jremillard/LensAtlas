"""US12800886B2/example-2: zoom lens, 27 elements, 4.26 to 65.29 mm, f/1.87 to 3.06. RayOptics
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
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d21, d28, d30, d33, d39
    1: (4.26, 1.87, 52.21, 0.47, -0.19, 39.54, 13.78, 45.34),
    2: (15.5, 1.87, 19.54, 34.56, 0.23, 7.88, 16.68, 39.59),
    3: (65.29, 3.06, 4.81, 50.47, 0.43, 4.97, 2.09, 40.98),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, 2.93295e-05, 5.02691e-07, 1.35804e-06, -2.29078e-07, 1.9643e-08, -9.93791e-10, 2.88206e-11, -3.56214e-13, -2.10419e-15, -2.64958e-17, 8.63402e-18, -2.68484e-19, 3.51972e-21, -1.77502e-23),
    3: (0.0, -2.44336e-05, 2.3625e-06, -5.96676e-07, 6.71936e-08, -8.04704e-09, 1.49253e-09, -1.92209e-10, 1.43219e-11, -5.85477e-13, 8.70708e-15, 2.91912e-16, -1.67551e-17, 3.17497e-19, -2.2409e-21),
    10: (0.0, -1.07786e-05, 3.6551e-06, -6.47589e-07, 1.13965e-07, -1.34289e-08, 1.0222e-09, -4.23846e-11, 2.65923e-13, 4.98125e-14, -9.2909e-16, -9.28559e-17, 5.32742e-18, -1.11408e-19, 8.66633e-22),
    35: (7.10084, 0.0, -1.09453e-05, 0.0, 1.58919e-09, 0.0, -1.94765e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d21, d28, d30, d33, d39):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (12211.103, 2.5, (1.83481, 42.7)),  # 1
        (30.014, 20.06, None),
        (-809.246, 2.0, (1.83481, 42.7)),
        (289.295, 6.77, None),
        (-103.864, 1.8, (1.83481, 42.7)),  # 5
        (-366.769, 0.15, None),
        (93.191, 3.39, (1.95906, 17.5)),
        (191.645, 1.67, None),
        (119.971, 7.96, (1.603, 65.4)),
        (-143.65, 4.41, None),  # 10
        (-3915.938, 4.55, (1.43387, 95.1)),
        (-100.849, 0.3, None),
        (-94.025, 1.7, (1.8, 29.8)),
        (-563.927, 0.18, None),
        (138.558, 1.7, (1.9165, 31.6)),  # 15
        (50.209, 15.72, (1.43875, 94.7)),
        (-68.242, 0.4, None),
        (105.486, 9.06, (1.43387, 95.1)),
        (-125.338, 0.4, None),
        (111.55, 7.77, (1.76385, 48.5)),  # 20
        (-185.845, d21, None),
        (120.162, 0.7, (2.001, 29.1)),
        (19.419, 3.86, None),
        (-103.913, 0.7, (1.43875, 94.7)),
        (38.94, 2.33, None),  # 25
        (219.02, 6.04, (1.85478, 24.8)),
        (-14.964, 0.7, (1.883, 40.8)),
        (123.675, d28, None),
        (28.588, 2.11, (1.64769, 33.8)),
        (50.473, d30, None),  # 30
        (-32.068, 0.8, (1.72916, 54.7)),
        (36.94, 2.57, (1.84666, 23.8)),
        (242.027, d33, None),
        (0.0, 1.2, None),  # 34: stop
        (62.453, 7.05, (1.59522, 67.7)),  # 35
        (-41.28, 0.2, None),
        (23.453, 7.21, (1.53172, 48.8)),
        (2133.833, 1.0, (1.883, 40.8)),
        (28.913, d39, None),
        (73.142, 4.66, (1.6398, 34.5)),  # 40
        (-61.591, 4.7, None),
        (2025.038, 0.9, (1.883, 40.8)),
        (30.653, 4.05, (1.48749, 70.2)),
        (891.785, 0.2, None),
        (45.385, 8.05, (1.43875, 94.7)),  # 45
        (-22.226, 0.9, (2.001, 29.1)),
        (-80.463, 0.13, None),
        (71.951, 5.72, (1.48749, 70.2)),
        (-35.437, 3.31, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 50
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 6.6, None),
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
