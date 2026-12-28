"""US8681432B2/example-4: zoom lens, 11 elements, 18.17 to 69.05 mm, f/2.89 to 5.94. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23
    1: (18.17, 2.89, 33.37, 0.47, 23.06, 13.26, 5.38),
    2: (35.35, 4.58, 20.75, 0.86, 8.94, 32.23, 2.21),
    3: (69.05, 5.94, 11.14, 13.54, 0.93, 46.37, 1.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2658.91, -7.62168e-06, 1.42295e-08, 0.0, 0.0),
    7: (0.18479, -8.63604e-06, 1.3006e-09, -4.06805e-10, 1.6121e-12),
    14: (-0.00820846, -1.11343e-05, -1.99977e-08, 7.05572e-10, -3.92137e-12),
    15: (188.011, 9.89225e-08, 2.88524e-08, 0.0, 0.0),
    23: (5.08936, 1.45132e-06, 1.02009e-09, -3.61854e-11, 2.95969e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (326.011, 1.9, (1.84666, 23.8)),  # 1
        (71.099, 3.06, (1.7725, 49.6)),
        (-8292.749, 0.17, None),
        (58.39, 2.99, (1.7725, 49.6)),
        (1267.702, d5, None),  # 5
        (1350.283, 1.5, (1.854, 40.4)),
        (16.28, 6.0, None),
        (-57.041, 1.04, (1.6968, 55.5)),
        (84.563, 0.06, None),
        (27.402, 0.0, None),  # 10
        (27.402, 0.0, None),
        (27.426, 2.54, (1.94595, 18)),
        (72.354, d13, None),
        (17.991, 2.81, (1.854, 40.4)),
        (174.096, 0.14, None),  # 15
        (13.656, 4.31, (1.7725, 49.6)),
        (-1213.432, 0.58, (1.80518, 25.5)),
        (8.817, 1.62, None),
        (-339.608, 2.19, (1.56907, 71.3)),
        (-36.651, 1.24, None),  # 20
        (0.0, d21, None),  # 21: stop
        (95.177, 5.75, (1.55332, 71.7)),
        (-51.473, d23, None),
        (0.0, 2.3, (1.51633, 64.1)),
        (0.0, 1.47, None),  # 25
        (0.0, 1.47, (1.51633, 64.1)),
        (0.0, 0.73, None),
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
