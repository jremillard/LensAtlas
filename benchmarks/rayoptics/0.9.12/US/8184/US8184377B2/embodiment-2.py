"""US8184377B2/embodiment-2: zoom lens, 13 elements, 3.95 to 117.99 mm, f/2.77 to 5.76. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d22, d24
    1: (3.95, 2.77, 44.9, 0.78, 30.98, 11.13, 1.9, 2.69, 6.88),
    2: (7.34, 3.34, None, 6.46, 16.87, 8.04, 1.91, 5.91, 8.79),
    3: (21.44, 4.34, None, 25.81, 5.76, 5.6, 1.93, 8.63, 16.03),
    4: (117.99, 5.76, None, 50.32, 1.57, 1.32, 1.96, 24.05, 10.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.845926, 3.70989e-05, -1.14391e-07, 0.0),
    15: (0.0723287, -1.1209e-04, -1.00884e-06, -3.88181e-08),
    16: (-10.0023, 2.35114e-04, 0.0, 0.0),
    25: (-48.2923, -1.50317e-04, 2.85996e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.2, 1.6, (1.8, 29.8)),  # 1
        (41.164, 6.05, (1.497, 81.5)),
        (1981.992, 0.18, None),
        (42.972, 3.38, (1.713, 53.9)),
        (163.523, d5, None),  # 5
        (120.14, 1.0, (1.804, 46.6)),
        (8.988, 3.38, None),
        (21.988, 0.8, (1.8596, 40.4)),
        (11.179, 2.96, None),
        (-121.625, 0.7, (1.816, 46.6)),  # 10
        (30.103, 0.3, None),
        (16.537, 2.12, (1.92286, 18.9)),
        (73.84, d13, None),
        (0.0, d14, None),  # 14: stop
        (7.856, 2.62, (1.58313, 59.4)),  # 15
        (21.34, 3.07, None),
        (17.051, 0.7, (1.80518, 25.4)),
        (8.004, 0.32, None),
        (9.507, 2.79, (1.48749, 70.2)),
        (-9.954, d20, None),  # 20
        (-7.647, 0.7, (1.7725, 49.6)),
        (-16.822, d22, None),
        (28.147, 1.7, (1.48749, 70.2)),
        (-96.067, d24, None),
        (68.321, 1.0, (1.55332, 71.7)),  # 25
        (153.178, 1.0, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
