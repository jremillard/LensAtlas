"""US7880975B2/embodiment-5: zoom lens, 13 elements, 4.93 to 127.97 mm, f/2.41 to 5.66. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d18, d21, d24
    1: (4.93, 2.41, 37.87, 0.95, 20.72, 10.36, 5.02, 6.0, 2.0),
    2: (11.57, 2.85, 18.32, 11.36, 11.0, 6.94, 8.51, 8.57, 2.1),
    3: (127.97, 5.66, 1.71, 28.96, 0.71, 1.14, 25.28, 0.54, 0.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.286945, 4.16214e-07, 2.67932e-10, -7.20494e-13, 2.60443e-15),
    6: (109.096, -9.84834e-05, 8.25521e-06, -1.31249e-07, 7.68951e-10),
    7: (0.855721, -3.42147e-04, 4.4743e-06, 2.1801e-07, -7.31836e-09),
    14: (-1.18516, 2.92303e-04, 2.55547e-06, 8.04274e-09, -1.67373e-09),
    16: (-309.369, 2.17223e-04, -1.50751e-05, 5.72254e-07, -1.43491e-09),
    19: (1.14824, 4.01887e-06, -9.3842e-07, 3.92096e-08, -4.61768e-10),
}  # fmt: skip


def rows(d5, d12, d13, d18, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.175, 1.7, (1.84666, 23.9)),  # 1
        (36.572, 5.75, (1.43875, 95)),
        (-478.949, 0.1, None),
        (30.0, 4.98, (1.618, 63.3)),
        (252.025, d5, None),  # 5
        (-90.229, 1.0, (2.0033, 28.3)),
        (9.357, 3.48, None),
        (-19.074, 0.9, (1.62041, 60.3)),
        (13.515, 0.0, None),
        (13.515, 1.94, (1.92286, 18.9)),  # 10
        (-131.736, 0.0, None),
        (0.0, d12, None),
        (0.0, d13, None),  # 13: stop
        (7.241, 3.57, (1.801, 35)),
        (209.387, 0.7, None),  # 15
        (48.547, 0.6, (2.0033, 28.3)),
        (4.621, 2.96, (1.497, 81.5)),
        (0.0, d18, None),
        (22.015, 3.12, (1.83481, 42.7)),
        (-13.113, 0.5, (1.84666, 23.9)),  # 20
        (-50.136, d21, None),
        (128.008, 1.0, (1.84666, 23.9)),
        (-39.986, 0.5, (1.83481, 42.7)),
        (-761.335, d24, None),
        (0.0, 0.75, (1.51633, 64.1)),  # 25
        (0.0, 0.14, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
