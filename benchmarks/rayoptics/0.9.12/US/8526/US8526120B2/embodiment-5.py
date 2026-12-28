"""US8526120B2/embodiment-5: zoom lens, 23 elements, 8.8 to 12.62 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24
    1: (8.8, 1.9, 32.01, 3.39, 234.91, 3.54),
    2: (24.99, 1.9, 12.41, 76.44, 151.46, 13.95),
    3: (70.95, 1.9, 4.43, 117.39, 95.3, 29.15),
    4: (201.45, 1.95, 1.56, 139.65, 50.78, 51.42),
    5: (572.0, 3.3, 0.55, 151.4, 5.5, 84.95),
    6: (12.62, 1.9, 23.55, 33.39, 201.76, 6.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (-0.957673, 3.52225e-08, -2.48997e-11, 3.23822e-14, -7.51296e-18, 1.56309e-21),
}  # fmt: skip


def rows(d10, d17, d24):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (448.419, 4.0, (1.801, 35)),  # 1
        (212.684, 0.85, None),
        (211.447, 24.52, (1.43387, 95.1)),
        (6849.858, 18.32, None),
        (257.592, 21.59, (1.43387, 95.1)),  # 5
        (-2037.002, 0.25, None),
        (248.784, 15.76, (1.43875, 94.9)),
        (3052.907, 0.99, None),
        (145.384, 10.81, (1.456, 90.3)),
        (219.063, d10, None),  # 10
        (3865.185, 2.0, (2.0033, 28.3)),
        (41.625, 8.74, None),
        (-65.788, 1.9, (1.834, 37.2)),
        (305.044, 4.78, None),
        (-55.103, 1.9, (1.762, 40.1)),  # 15
        (81.848, 7.67, (1.92286, 18.9)),
        (-76.288, d17, None),
        (324.833, 7.08, (1.5924, 68.3)),
        (-127.525, 0.2, None),
        (138.031, 6.82, (1.497, 81.5)),  # 20
        (-340.503, 0.2, None),
        (68.786, 2.5, (1.80515, 25.5)),
        (42.833, 12.66, (1.497, 81.5)),
        (807.348, d24, None),
        (0.0, 3.08, None),  # 25: stop
        (-71.873, 1.8, (1.816, 46.6)),
        (65.233, 5.93, (1.80809, 22.8)),
        (-348.521, 9.47, None),
        (-123.362, 3.6, (1.816, 46.6)),
        (38.29, 14.61, (1.78472, 25.7)),  # 30
        (114.237, 15.0, None),
        (5487.241, 9.1, (1.48749, 70.2)),
        (-47.51, 0.53, None),
        (-391.597, 2.1, (1.80518, 25.4)),
        (82.401, 8.93, (1.48749, 70.2)),  # 35
        (-51.883, 0.2, None),
        (-801.568, 8.23, (1.51823, 58.9)),
        (-41.352, 2.1, (1.834, 37.2)),
        (-91.402, 1.23, None),
        (58.749, 7.61, (1.51633, 64.1)),  # 40
        (-685.478, 5.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 15.0, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
