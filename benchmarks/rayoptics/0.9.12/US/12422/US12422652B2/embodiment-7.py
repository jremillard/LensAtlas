"""US12422652B2/embodiment-7: zoom lens, 29 elements, 15.91 to 118.84 mm, f/2.72 to 3.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33, d34
    1: (15.91, 2.72, 42.93, 1.5, 44.44, 11.81, 4.71, 2.0),
    2: (45.76, 2.72, 17.92, 38.75, 6.63, 16.16, 0.59, 2.34),
    3: (118.84, 3.65, 7.1, 57.16, 2.19, 2.81, 0.5, 1.81),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-1076.93, -1.50134e-06, 1.12115e-06, -2.59911e-08, 1.9194e-09, -1.25281e-10, 6.59131e-12, -2.69925e-13, 8.27377e-15, -1.52237e-16, -1.35783e-19, 8.26987e-20, -1.86448e-21, 1.72102e-23, -5.53455e-26),
    8: (-0.561776, -2.02504e-07, 6.01042e-07, -3.5845e-09, 4.01879e-10, -1.86015e-11, 2.18544e-13, 1.73697e-14, -8.57671e-16, 1.51797e-17, -1.01545e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-2.92314, -2.04612e-06, 5.28329e-06, -8.07752e-08, -5.13287e-08, 1.71289e-08, -2.68675e-09, 2.48784e-10, -1.33504e-11, 3.67585e-13, -3.61948e-15, 0.0, 0.0, 0.0, 0.0),
    29: (1.85043, 7.03908e-08, -2.6257e-06, 2.56255e-07, -1.0012e-07, 2.14014e-08, -2.83515e-09, 2.4229e-10, -1.28862e-11, 3.4844e-13, 1.83187e-15, -4.91305e-16, 1.77472e-17, -3.42057e-19, 3.41386e-21),
}  # fmt: skip


def rows(d18, d25, d28, d33, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (802.648, 2.8, (1.801, 35)),  # 1
        (42.334, 28.82, None),
        (-70.803, 2.2, (1.63854, 55.4)),
        (253.576, 0.15, None),
        (162.711, 7.81, (1.95906, 17.5)),  # 5
        (-378.441, 1.38, None),
        (193.823, 15.69, (1.53775, 74.7)),
        (-92.436, 6.03, None),
        (331.302, 11.96, (1.48749, 70.2)),
        (-88.518, 2.1, (1.84666, 23.8)),  # 10
        (-167.39, 0.2, None),
        (129.429, 2.1, (1.80518, 25.4)),
        (56.391, 11.08, (1.43875, 94.7)),
        (282.158, 0.2, None),
        (164.743, 7.14, (1.43387, 95.1)),  # 15
        (-264.424, 0.2, None),
        (216.988, 8.39, (1.76385, 48.5)),
        (-139.131, d18, None),
        (67.94, 1.25, (2.001, 29.1)),
        (23.57, 7.12, None),  # 20
        (-41.938, 0.9, (1.59522, 67.7)),
        (29.876, 5.75, (1.85478, 24.8)),
        (-80.323, 2.45, None),
        (-25.598, 0.9, (1.83481, 42.7)),
        (-44.148, d25, None),  # 25
        (-38.333, 0.9, (1.603, 65.4)),
        (110.41, 3.01, (1.85478, 24.8)),
        (1191.968, d28, None),
        (72.032, 5.3, (1.90525, 35)),
        (-145.83, 0.2, None),  # 30
        (-314.945, 1.2, (1.95375, 32.3)),
        (447.811, 3.56, (1.618, 63.3)),
        (-111.378, d33, None),
        (0.0, d34, None),  # 34: stop
        (167.521, 1.1, (2.001, 29.1)),  # 35
        (47.984, 8.31, (1.497, 81.5)),
        (-65.103, 0.57, None),
        (97.838, 6.56, (1.51633, 64.1)),
        (-51.367, 1.1, (1.83481, 42.7)),
        (520.552, 46.29, None),  # 40
        (71.881, 8.0, (1.43875, 94.7)),
        (-50.471, 4.2, None),
        (109.502, 9.45, (1.8081, 22.8)),
        (-37.46, 1.1, (2.001, 29.1)),
        (116.922, 0.99, None),  # 45
        (86.066, 11.09, (1.51742, 52.4)),
        (-25.435, 1.2, (1.8919, 37.1)),
        (52.611, 1.94, None),
        (39.946, 8.8, (1.48749, 70.2)),
        (-50.176, 40.1, None),  # 50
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
