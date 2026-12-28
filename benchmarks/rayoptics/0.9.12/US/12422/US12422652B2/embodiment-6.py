"""US12422652B2/embodiment-6: zoom lens, 29 elements, 15.83 to 116.78 mm, f/2.72 to 3.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d34
    1: (15.83, 2.72, 43.07, 1.5, 32.9, 13.46, 4.0),
    2: (43.95, 2.72, 18.61, 29.82, 4.07, 16.48, 1.49),
    3: (116.78, 3.65, 7.22, 43.81, 3.25, 0.8, 4.0),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (3463510.0, -1.04177e-06, 8.89298e-07, -2.67053e-08, 2.22014e-09, -1.32296e-10, 6.64596e-12, -2.69735e-13, 8.25887e-15, -1.52521e-16, -1.29611e-19, 8.27153e-20, -1.86084e-21, 1.72111e-23, -5.65689e-26),
    8: (-0.411347, 7.84263e-08, 7.73068e-07, -1.05783e-09, 1.98062e-10, -7.44048e-12, -3.68208e-13, 3.86879e-14, -1.32661e-15, 2.08018e-17, -1.29935e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-16.3671, 3.47434e-07, 5.01302e-06, 4.42491e-08, -4.33711e-08, 1.34016e-08, -2.43207e-09, 2.5488e-10, -1.4857e-11, 4.35183e-13, -4.67044e-15, 0.0, 0.0, 0.0, 0.0),
    29: (-0.568897, -9.14979e-07, -2.11632e-06, 2.5647e-07, -1.12321e-07, 2.32919e-08, -2.93486e-09, 2.42773e-10, -1.28336e-11, 3.52411e-13, 1.89637e-15, -5.09488e-16, 1.73771e-17, -2.88355e-19, 2.45582e-21),
}  # fmt: skip


def rows(d18, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-89413.671, 2.8, (1.7936, 37.1)),  # 1
        (43.169, 29.32, None),
        (-85.464, 2.2, (1.64, 60.1)),
        (207.517, 0.15, None),
        (149.813, 8.99, (1.92286, 18.9)),  # 5
        (-350.031, 1.13, None),
        (188.369, 13.87, (1.497, 81.5)),
        (-94.494, 10.34, None),
        (328.251, 9.69, (1.48749, 70.2)),
        (-147.291, 2.1, (1.84666, 23.8)),  # 10
        (-183.332, 0.2, None),
        (359.78, 2.1, (1.84666, 23.8)),
        (59.688, 13.61, (1.497, 81.5)),
        (-470.525, 0.2, None),
        (187.907, 9.01, (1.43875, 94.7)),  # 15
        (-183.294, 2.0, None),
        (137.951, 10.99, (1.76385, 48.5)),
        (-164.814, d18, None),
        (111.441, 1.25, (2.001, 29.1)),
        (24.326, 6.93, None),  # 20
        (-36.958, 0.9, (1.59522, 67.7)),
        (30.033, 8.62, (1.85478, 24.8)),
        (-52.167, 3.6, None),
        (-26.178, 0.9, (1.83481, 42.7)),
        (-62.62, d25, None),  # 25
        (-37.952, 0.9, (1.603, 65.4)),
        (102.754, 2.05, (1.85478, 24.8)),
        (3587.812, d28, None),
        (57.54, 8.76, (1.90525, 35)),
        (-123.886, 0.2, None),  # 30
        (717.433, 1.2, (1.95375, 32.3)),
        (62.604, 5.99, (1.618, 63.3)),
        (-441.313, 3.0, None),
        (0.0, d34, None),  # 34: stop
        (165.568, 1.8, (2.001, 29.1)),  # 35
        (54.607, 7.28, (1.497, 81.5)),
        (-61.491, 0.9, None),
        (102.223, 9.26, (1.51633, 64.1)),
        (-44.173, 1.11, (1.83481, 42.7)),
        (287.865, 37.96, None),  # 40
        (57.232, 10.58, (1.43875, 94.7)),
        (-48.113, 4.16, None),
        (157.256, 8.88, (1.8081, 22.8)),
        (-30.967, 1.1, (2.001, 29.1)),
        (451.915, 1.0, None),  # 45
        (176.815, 8.41, (1.51742, 52.4)),
        (-25.166, 1.2, (1.8919, 37.1)),
        (58.27, 0.91, None),
        (37.662, 11.12, (1.48749, 70.2)),
        (-58.875, 40.24, None),  # 50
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
