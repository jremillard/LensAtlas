"""US8964302B2/example-4: zoom lens, 10 elements, 3.83 to 18.385 mm, f/3.98 to 6.53. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d18, d20
    1: (3.83, 3.978, 45.25, 0.5, 5.963, 9.179, 2.0, 1.149),
    2: (10.0, 4.5, None, 4.125, 2.338, 4.665, 4.267, 3.396),
    3: (18.385, 6.528, None, 5.563, 0.9, 1.0, 7.37, 3.958),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -1.5228e-04, -8.8357e-07, 7.4493e-08, -4.5899e-09, -1.0472e-20),
    6: (0.0, 1.6162e-04, -1.0807e-06, 4.9184e-08, -3.4588e-09, 1.1864e-20),
    7: (0.0, 2.4991e-04, 3.1939e-05, -2.1248e-06, 0.0, -4.7889e-21),
    8: (0.5329, -3.0224e-03, -4.4638e-06, -2.8568e-06, -3.7233e-07, -3.8813e-21),
    14: (0.0, -5.7955e-04, -1.3733e-05, 6.9906e-07, -6.3412e-08, 0.0),
    15: (0.0, 9.9957e-04, -1.6767e-05, 5.5567e-07, -4.7156e-08, 0.0),
    18: (0.0, -5.1917e-04, 2.7281e-05, -6.384e-07, -2.3625e-08, 0.0),
    19: (0.0, -5.9562e-04, 6.4084e-04, -8.2563e-05, 2.3558e-06, -1.3765e-22),
    20: (0.0, -4.9051e-04, 6.6459e-04, -8.3212e-05, 2.7646e-06, -7.1137e-23),
    21: (0.0, 1.3635e-03, -7.8212e-05, 1.5954e-06, -1.3449e-08, 4.4192e-12),
    22: (0.0, 3.7006e-03, -2.1949e-04, 5.5607e-06, -5.1e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (122.224, 0.4, (2.0017, 20.6)),  # 1
        (8.624, 2.026, None),
        (0.0, 7.9, (1.92286, 20.88)),
        (0.0, 0.2, None),
        (11.55, 2.592, (1.7432, 49.29)),  # 5
        (-12.367, d6, None),
        (-9.751, 0.5, (1.8061, 40.88)),
        (4.956, 1.327, None),
        (11.679, 2.0, (1.84666, 23.78)),
        (-8.453, 0.705, None),  # 10
        (-5.529, 0.4, (1.91082, 35.25)),
        (-16.191, d12, None),
        (0.0, d13, None),  # 13: stop
        (6.075, 2.979, (1.4971, 81.56)),
        (-8.479, 3.491, None),  # 15
        (236.566, 0.4, (2.001, 29.13)),
        (4.428, 2.527, (1.4971, 81.56)),
        (-11.299, d18, None),
        (-13.668, 0.6, (1.53071, 55.69)),
        (9.455, d20, None),  # 20
        (12.474, 3.409, (1.53071, 55.69)),
        (-7.809, 1.884, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
