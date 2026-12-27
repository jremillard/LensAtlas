"""US9088724B2/example-5: zoom lens, 11 elements, 4.55 to 87.83 mm, f/3.81 to 6.95. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (4.55, 3.81, 40.56, 0.12, 21.62, 3.09, 1.5, 2.81),
    2: (20.0, 6.4, None, 9.03, 7.73, 4.8, 7.68, 2.23),
    3: (87.83, 6.95, None, 19.88, 0.14, 3.31, 10.83, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.05, -2.18258e-05, -2.42987e-08, 0.0),
    4: (0.0, 1.68062e-06, 9.96269e-08, 0.0),
    7: (0.0, -2.142e-04, -1.33123e-05, 0.0),
    8: (0.0, -4.55648e-04, -5.03409e-06, 0.0),
    9: (-0.346, 2.65954e-04, -1.38245e-05, 0.0),
    10: (0.0, 3.63978e-04, -2.40843e-05, 0.0),
    12: (0.032, -3.72331e-04, -1.62761e-05, 5.32199e-07),
    13: (0.0, 6.57111e-04, -2.04252e-05, 9.69213e-07),
    22: (0.146, 5.00654e-04, -1.675e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.404, 0.8, (1.8081, 22.76)),  # 1
        (14.066, 0.1, None),
        (12.768, 3.71, (1.43875, 94.93)),
        (-94.494, d4, None),
        (-1187.563, 0.4, (2.001, 29.13)),  # 5
        (6.542, 3.0, None),
        (92.576, 1.8, (2.103, 18.05)),
        (-15.441, 0.19, None),
        (-10.497, 0.4, (1.72903, 54.04)),
        (66.198, d10, None),  # 10
        (0.0, 0.66, None),  # 11: stop
        (5.393, 1.53, (1.61881, 63.85)),
        (-26.412, 0.83, None),
        (16.838, 1.0, (1.58267, 46.42)),
        (-81.02, 0.4, (1.91082, 35.25)),  # 15
        (3.923, 0.12, None),
        (4.201, 1.79, (1.51633, 64.14)),
        (-9.498, d18, None),
        (-17.541, 0.4, (1.72916, 54.68)),
        (6.839, d20, None),  # 20
        (-870.491, 1.98, (1.7432, 49.29)),
        (-8.469, d22, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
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
