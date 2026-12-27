"""US10502937B2/example-18: zoom lens, 13 elements, 3.9 to 57.28 mm, f/1.62 to 3.53. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19
    1: (3.9, 1.62, 44.49, 0.6, 42.39, 10.56, 3.06, 8.51),
    2: (14.94, 2.65, None, 24.79, 18.2, 2.42, 7.46, 12.25),
    3: (57.28, 3.53, None, 41.72, 1.27, 1.2, 14.26, 6.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.05088e-05, -9.89939e-07, 5.39911e-09, -2.86165e-11),
    9: (0.0, -1.55537e-05, -9.45234e-07, 5.80775e-09, -1.24163e-11),
    13: (0.0, 1.08488e-05, 7.95359e-08, 0.0, 0.0),
    14: (0.0, 4.20909e-05, 3.88176e-08, 0.0, 0.0),
    18: (0.0, -1.55872e-04, 7.168e-07, 0.0, 0.0),
    19: (0.0, -2.22811e-04, -4.00081e-07, 0.0, 0.0),
    20: (0.0, 4.41342e-05, 5.95755e-07, 0.0, 0.0),
    21: (0.0, 1.82459e-04, 6.24812e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.19, 1.6, (2.001, 29.13)),  # 1
        (39.861, 9.65, (1.6516, 58.55)),
        (455.716, 0.25, None),
        (38.804, 5.65, (1.72916, 54.68)),
        (117.303, d5, None),  # 5
        (104.067, 1.0, (1.7725, 49.6)),
        (9.697, 6.5, None),
        (-20.736, 0.8, (1.8208, 42.71)),
        (22.32, 3.2, None),
        (60.66, 4.48, (1.85478, 24.8)),  # 10
        (-40.377, d11, None),
        (0.0, d12, None),  # 12: stop
        (20.221, 5.15, (1.80625, 40.91)),
        (-515.025, 2.29, None),
        (17.033, 1.08, (1.92119, 23.96)),  # 15
        (9.676, 4.3, (1.43875, 94.66)),
        (-28.538, d17, None),
        (-24.441, 1.0, (1.53071, 55.69)),
        (14.433, d19, None),
        (20.095, 5.0, (1.53071, 55.69)),  # 20
        (-20.556, 1.18, None),
        (22.434, 0.96, (1.85478, 24.8)),
        (7.755, 4.2, (1.6779, 55.34)),
        (-47.865, 1.9, None),
        (0.0, 1.66, (1.51633, 64.14)),  # 25
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
