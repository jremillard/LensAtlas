"""US10955647B2/embodiment-5: zoom lens, 28 elements, 8.2 to 820 mm, f/1.8 to 4.3. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d15, d17, d23, d28
    1: (8.2, 1.8, 33.85, 4.14, 1.71, 287.83, 3.91, 2.99),
    2: (25.93, 1.8, 11.98, 96.85, 1.49, 173.3, 14.77, 14.17),
    3: (100.0, 1.8, 3.15, 158.05, 4.89, 93.94, 6.06, 37.63),
    4: (340.0, 1.8, 0.93, 184.66, 3.13, 46.23, 5.93, 60.63),
    5: (820.0, 4.3, 0.38, 192.85, 1.49, 3.22, 10.25, 92.77),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    11: (0.0, 2.28615e-06, 0.0, -1.38289e-09, 0.0, 7.22628e-12, 0.0, -4.35752e-14, 0.0, 1.34169e-16, 0.0, -1.96183e-19, 0.0, 1.10092e-22),
    17: (0.0, -1.76959e-07, 0.0, -1.58573e-10, 0.0, 2.80712e-13, 0.0, -2.98755e-17, 0.0, -3.73787e-18, 0.0, 9.74883e-21, 0.0, -7.35536e-24),
    19: (0.0, 2.97276e-07, 0.0, 2.55441e-12, 0.0, -7.60558e-15, 0.0, 3.19715e-17, 0.0, -3.61423e-20, 0.0, 1.79078e-23, 0.0, -3.33963e-27),
    27: (0.0, -3.10347e-07, 0.0, 2.06311e-11, 0.0, -2.66872e-13, 0.0, 9.66509e-16, 0.0, -3.30933e-18, 1.43782e-19, -2.42884e-21, 1.37717e-23, 2.13705e-26),
}  # fmt: skip


def rows(d10, d15, d17, d23, d28):
    """Surfaces 1 to 54: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (8902.108, 5.5, (1.83481, 42.7)),  # 1
        (293.031, 2.0, None),
        (299.654, 31.11, (1.43387, 95.1)),
        (-514.323, 24.93, None),
        (303.463, 19.33, (1.43387, 95.1)),  # 5
        (6129.826, 0.11, None),
        (247.81, 24.0, (1.43387, 95.1)),
        (-7103.045, 1.5, None),
        (181.463, 14.73, (1.43875, 94.7)),
        (337.177, d10, None),  # 10
        (-189.283, 2.2, (2.0033, 28.3)),
        (37.392, 11.68, None),
        (-43.412, 1.45, (1.8, 29.8)),
        (53.807, 13.14, (1.89286, 20.4)),
        (-37.787, d15, None),  # 15
        (-33.15, 2.0, (1.816, 46.6)),
        (-95.423, d17, None),
        (138.006, 10.59, (1.72916, 54.7)),
        (-541.134, 9.75, None),
        (147.036, 14.32, (1.497, 81.5)),  # 20
        (-160.091, 1.73, None),
        (173.675, 2.6, (1.85478, 24.8)),
        (80.581, d23, None),
        (79.073, 13.02, (1.43875, 94.7)),
        (-620.461, 2.5, (1.85478, 24.8)),  # 25
        (399.958, 2.39, None),
        (249.933, 8.86, (1.60311, 60.6)),
        (-170.411, d28, None),
        (0.0, 3.71, None),  # 29: stop
        (449.878, 1.4, (1.83481, 42.7)),  # 30
        (27.895, 1.61, None),
        (28.611, 4.45, (1.8081, 22.8)),
        (97.758, 3.91, None),
        (-69.884, 1.4, (1.883, 40.8)),
        (-746.85, 6.6, None),  # 35
        (-54.726, 1.5, (1.83481, 42.7)),
        (35.393, 5.14, (1.72825, 28.5)),
        (-2426.736, 0.2, None),
        (45.076, 2.5, (2.001, 29.1)),
        (33.751, 10.15, (1.51742, 52.4)),  # 40
        (-79.544, 12.06, None),
        (203.499, 4.46, (1.54814, 45.8)),
        (-71.346, 1.7, None),
        (-180.657, 1.5, (1.883, 40.8)),
        (41.688, 7.0, (1.43875, 94.7)),  # 45
        (-62.169, 0.2, None),
        (109.04, 6.46, (1.51633, 64.1)),
        (-38.028, 1.5, (1.9165, 31.6)),
        (-95.371, 0.2, None),
        (93.456, 5.02, (1.58144, 40.8)),  # 50
        (-76.83, 6.15, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 13.3, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
