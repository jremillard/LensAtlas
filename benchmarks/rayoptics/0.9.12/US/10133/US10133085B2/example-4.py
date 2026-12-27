"""US10133085B2/example-4: zoom lens, 15 elements, 11.865 to 92.797 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d14, d21, d28
    1: (11.865, 4.1, 43.0, 0.7, 3.974, 21.681, 15.967, 0.9, 15.033737),
    2: (32.579, 4.1, None, 22.674, 4.357, 9.403, 5.0, 13.772, 15.126341),
    3: (92.797, 4.1, None, 48.654, 6.163, 2.333, 1.3, 30.652, 15.262992),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -7.0773e-06, 7.8081e-09, 1.9471e-10, -1.2393e-12, 2.435e-15),
    7: (0.0, -4.3159e-05, -2.2982e-08, -4.7731e-09, 5.0846e-11, -2.9867e-13),
    12: (0.0, 1.2716e-05, 1.0413e-07, 3.1045e-10, -1.6671e-11, 1.4128e-13),
    13: (0.0, 1.1189e-06, 1.007e-07, -6.7178e-10, -4.0044e-12, 5.8055e-14),
    15: (0.0, -2.75e-05, 4.1983e-08, -2.35e-10, 6.5686e-13, 0.0),
    16: (0.0, 2.507e-05, -3.9727e-10, 9.4425e-12, 1.7328e-13, 0.0),
    21: (0.0, 3e-06, 0.0, 0.0, 0.0, 0.0),
    22: (0.0, 2.9759e-06, 2.0483e-09, 4.8773e-11, 0.0, 0.0),
    25: (0.0, 3.9357e-06, -4.0017e-09, 3.9089e-12, 4.0839e-13, 1.8703e-15),
    26: (0.0, 3.8081e-05, -4.7568e-08, 3.6695e-11, 1.1185e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.248, 1.8, (2.0033, 28.27)),  # 1
        (52.789, 7.5, (1.53775, 74.7)),
        (200.0, 0.1, None),
        (57.884, 5.214, (1.53775, 74.7)),
        (170.0, d5, None),  # 5
        (119.294, 1.4, (1.88202, 37.22)),
        (12.115, 8.0, None),
        (-29.183, 1.1, (1.59282, 68.63)),
        (461.667, 0.1, None),
        (43.964, 3.909, (1.85478, 24.8)),  # 10
        (-38.517, d11, None),
        (-21.0, 0.9, (1.53775, 74.7)),
        (436.011, d13, None),
        (0.0, d14, None),  # 14: stop
        (20.0, 6.196, (1.59201, 67.02)),  # 15
        (-34.217, 0.1, None),
        (122.976, 6.064, (1.53775, 74.7)),
        (-42.576, 0.1, None),
        (-80.617, 0.8, (1.91082, 35.25)),
        (16.371, 8.248, (1.48749, 70.23)),  # 20
        (-24.0, d21, None),
        (-303.081, 0.8, (1.76802, 49.24)),
        (15.847, 2.1, (1.8081, 22.76)),
        (26.006, 13.081, None),
        (22.916, 9.8, (1.497, 81.54)),  # 25
        (-22.681, 0.701, None),
        (-32.933, 1.523, (1.91082, 35.25)),
        (-107.492, d28, None),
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
