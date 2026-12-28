"""US9628714B2/embodiment-7: zoom lens, 12 elements, 3.1 to 30.23 mm, f/1.85 to 4.48. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (3.1, 1.85, 30.14, 0.36, 11.15, 4.29, 3.41),
    2: (12.92, 2.68, 7.93, 7.93, 3.59, 2.13, 5.58),
    3: (30.23, 4.48, 3.41, 10.58, 0.93, 4.47, 3.23),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7
    15: (-0.92755, 0.0, 9.79276e-06, 0.0, 7.68687e-07),
    16: (-8.77184, 0.0, 2.69465e-05, 0.0, 0.0),
    20: (-1.3733, 4.29149e-05, 0.0, 2.12666e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.682, 0.84, (1.84666, 23.9)),  # 1
        (13.496, 3.59, (1.6968, 55.5)),
        (-150.301, 0.12, None),
        (12.108, 1.84, (1.83481, 42.7)),
        (29.322, d5, None),  # 5
        (29.491, 0.42, (1.883, 40.8)),
        (3.528, 1.24, None),
        (20.11, 0.39, (1.83481, 42.7)),
        (7.7, 0.93, None),
        (-11.509, 0.39, (1.7725, 49.6)),  # 10
        (30.542, 0.26, None),
        (9.908, 0.89, (1.92286, 18.9)),
        (-99.647, d13, None),
        (0.0, 0.99, None),  # 14: stop
        (5.592, 2.1, (1.58313, 59.4)),  # 15
        (-11.955, 0.3, None),
        (7.431, 1.23, (1.48749, 70.2)),
        (-42.954, 0.36, (1.8061, 33.3)),
        (4.822, d19, None),
        (8.665, 2.16, (1.58313, 59.4)),  # 20
        (-4.652, 0.36, (1.84666, 23.9)),
        (-8.722, d22, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 1.07, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
