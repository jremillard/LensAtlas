"""US12013520B2/embodiment-2: zoom lens, 24 elements, 5.1 to 99.97 mm, f/1.89 to 3.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d17, d24, d27, d32
    1: (5.1, 1.89, 47.14, 0.7, 30.93, 17.97, 14.56),
    2: (25.0, 1.89, 12.41, 37.71, 3.12, 19.21, 4.12),
    3: (99.97, 3.09, 3.15, 48.45, 3.14, 1.69, 10.88),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-2.00107, -1.59188e-06, 1.10973e-06, -1.25946e-07, 7.5722e-09, 1.63633e-12, -1.80903e-11, 7.13431e-13, -6.63204e-15, -1.16204e-16, -4.31184e-19, 7.9873e-20, 4.41491e-22, -4.07184e-23, 3.59526e-25),
    10: (0.319845, -1.33889e-07, 9.27271e-07, 1.74292e-08, -4.19167e-09, 4.48536e-10, -2.51571e-11, 7.23194e-13, -4.80914e-15, -2.71872e-16, 6.37532e-18, -1.40477e-19, 8.83496e-21, -2.49061e-22, 2.32484e-24),
    18: (2.0, 5.78892e-06, 9.51878e-06, -1.25384e-06, 4.67898e-07, -1.2101e-07, 1.82309e-08, -2.55969e-09, 5.53819e-10, -9.46183e-11, 8.12146e-12, -1.18997e-13, -3.54721e-14, 2.78157e-15, -6.73362e-17),
    28: (-2.00001, 0.0, -2.87526e-06, 0.0, 3.63896e-09, 0.0, -3.03565e-12, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d24, d27, d32):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (174.041, 2.7, (1.83481, 42.7)),  # 1
        (40.624, 19.15, None),
        (-1313.075, 2.1, (1.83481, 42.7)),
        (354.389, 8.34, None),
        (-88.12, 2.1, (1.804, 46.5)),  # 5
        (-1624.589, 0.15, None),
        (115.265, 4.13, (1.95906, 17.5)),
        (238.199, 3.07, None),
        (123.287, 13.57, (1.497, 81.5)),
        (-79.214, 5.65, None),  # 10
        (111.728, 2.0, (1.85478, 24.8)),
        (51.788, 15.57, (1.43875, 94.7)),
        (-254.503, 0.3, None),
        (137.921, 11.19, (1.43387, 95.1)),
        (-106.737, 0.29, None),  # 15
        (74.652, 8.34, (1.76385, 48.5)),
        (1786.354, d17, None),
        (1005.944, 0.95, (2.001, 29.1)),
        (16.033, 3.97, None),
        (-187.77, 6.39, (1.85896, 22.7)),  # 20
        (-13.138, 0.7, (1.883, 40.8)),
        (55.404, 0.3, None),
        (27.266, 3.05, (1.6398, 34.5)),
        (300.985, d24, None),
        (-26.985, 0.8, (1.755, 52.3)),  # 25
        (32.854, 2.89, (1.85478, 24.8)),
        (785.921, d27, None),
        (56.082, 5.05, (1.59522, 67.7)),
        (-95.825, 0.2, None),
        (-510.689, 5.43, (1.56732, 42.8)),  # 30
        (-28.443, 1.0, (2.001, 29.1)),
        (-45.222, d32, None),
        (0.0, 39.89, None),  # 33: stop
        (112.601, 3.09, (1.80518, 25.4)),
        (-124.592, 2.06, None),  # 35
        (78.371, 0.9, (1.883, 40.8)),
        (20.087, 4.77, (1.51633, 64.1)),
        (45.784, 0.2, None),
        (29.919, 9.18, (1.43875, 94.7)),
        (-26.618, 0.9, (2.001, 29.1)),  # 40
        (-82.046, 0.49, None),
        (67.966, 5.9, (1.48749, 70.2)),
        (-37.203, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),  # 45
        (0.0, 7.41, None),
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
