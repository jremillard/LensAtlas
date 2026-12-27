"""US10247928B2/example-1: zoom lens, 11 elements, 3.26 to 10.72 mm, f/1.85 to 3.35. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d2, d10, d19, d21
    1: (3.26, 1.85, 46.42, 0.7, 25.72, 2.8, 2.13),
    2: (7.17, 2.61, None, 11.03, 9.21, 5.01, 6.09),
    3: (15.96, 4.44, None, 4.66, 2.1, 7.23, 17.36),
    4: (4.82, 2.16, None, 7.83, 16.01, 3.65, 3.86),
    5: (10.72, 3.35, None, 9.71, 4.94, 6.03, 10.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 9.42e-05, -5.4999e-07, 1.7387e-08, 4.1853e-11),
    6: (0.0, -1.17e-04, -4.1502e-07, -5.201e-08, 1.2772e-09),
    12: (0.0, -1.0896e-04, -5.2666e-07, -1.6e-08, 0.0),
    13: (0.0, 1.0717e-04, -1.1407e-06, 0.0, 0.0),
    22: (0.0, -9.1738e-06, -2.074e-05, 2.7346e-07, 0.0),
    23: (0.0, 4.2532e-04, -4.2106e-05, 1.3945e-06, -2.0731e-08),
}  # fmt: skip


def rows(d2, d10, d19, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.0, (1.51633, 64.14)),  # 1
        (0.0, d2, None),
        (16.483, 1.0, (1.90366, 31.32)),
        (9.136, 2.99, None),
        (25.002, 1.2, (1.74156, 49.21)),  # 5
        (7.954, 5.71, None),
        (-10.201, 0.8, (1.58313, 59.38)),
        (-22.001, 0.1, None),
        (58.579, 1.65, (1.94595, 17.98)),
        (-58.579, d10, None),  # 10
        (0.0, 0.4, None),  # 11: stop
        (9.459, 3.81, (1.74156, 49.21)),
        (-45.759, 0.59, None),
        (10.603, 2.45, (1.59282, 68.63)),
        (-36.803, 0.01, (1.56384, 60.67)),  # 15
        (-36.803, 0.5, (1.85478, 24.8)),
        (6.29, 1.3, None),
        (56.152, 1.37, (1.801, 34.97)),
        (-18.872, d19, None),
        (-34.286, 0.7, (1.84666, 23.78)),  # 20
        (66.271, d21, None),
        (15.842, 1.71, (1.80477, 40.89)),
        (-23.97, 1.0, None),
        (0.0, 1.32, (1.51633, 64.14)),
        (0.0, 0.51, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
