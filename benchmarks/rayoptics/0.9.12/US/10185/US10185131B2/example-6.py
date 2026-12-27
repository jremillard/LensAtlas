"""US10185131B2/example-6: zoom lens, 11 elements, 14.28 to 41.23 mm, f/3.78 to 6.2. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d15, d21
    1: (14.28, 3.78, 41.675, 16.39, 4.11, 1.85),
    2: (24.26, 4.91, None, 6.59, 4.03, 8.18),
    3: (41.23, 6.2, None, 0.7, 4.12, 18.6),
}

ASPHERES = {  # surface: K, A4, A6
    7: (-1.171, 3.90034e-05, 2.47055e-07),
    8: (0.0, 5.76059e-05, 0.0),
    16: (0.0, 5.40447e-05, -2.66457e-07),
    21: (0.0, -2.61663e-05, -2.68337e-07),
}  # fmt: skip


def rows(d6, d15, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.397, 0.9, (1.83481, 42.71)),  # 1
        (11.944, 5.12, None),
        (-33.318, 0.8, (1.816, 46.62)),
        (-104.401, 0.3, None),
        (22.063, 1.84, (1.92286, 18.9)),  # 5
        (40.0, d6, None),
        (11.402, 3.12, (1.6935, 53.21)),
        (-71.319, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (16.989, 1.61, (1.56732, 42.82)),  # 10
        (-25.938, 1.0, (1.84666, 23.78)),
        (11.99, 0.72, None),
        (27.742, 1.0, (1.883, 40.76)),
        (10.876, 2.04, (1.57501, 41.5)),
        (-14.549, d15, None),  # 15
        (-28.917, 2.32, (1.63493, 23.9)),
        (-15.0, 2.0, None),
        (-8.044, 0.8, (1.53071, 55.69)),
        (-20.001, 0.85, None),
        (-13.068, 1.0, (1.53071, 55.69)),  # 20
        (-29.347, d21, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 2.1, None),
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
