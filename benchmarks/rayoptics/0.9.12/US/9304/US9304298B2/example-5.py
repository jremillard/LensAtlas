"""US9304298B2/example-5: zoom lens, 10 elements, 3.82 to 18.34 mm, f/3.95 to 5.81. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (3.82, 3.95, 45.21, 0.45, 9.62, 5.16, 2.36, 1.63),
    2: (8.37, 5.3, None, 4.21, 5.86, 1.71, 3.86, 3.58),
    3: (18.34, 5.81, None, 9.17, 0.9, 0.9, 4.89, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.14157e-04, -1.06973e-06, 3.48137e-08, -4.7317e-10),
    6: (0.0, 2.1498e-04, -5.81892e-07, 1.89136e-08, 0.0),
    7: (0.0, -1.37355e-03, 3.80725e-05, -3.71709e-06, 1.23109e-07),
    8: (0.0, -1.3948e-03, 1.07385e-05, -1.0487e-05, 2.59529e-07),
    11: (0.0, -9.67484e-04, -8.06696e-06, 0.0, 0.0),
    13: (0.0, -4.08137e-04, 3.32884e-06, 0.0, 0.0),
    14: (0.0, 6.6117e-04, 4.54484e-06, 0.0, 0.0),
    20: (0.0, 7.76209e-04, -1.1382e-05, 8.78426e-08, 0.0),
    21: (0.0, 2.3639e-03, -3.72524e-05, 2.91395e-07, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-99567.235, 0.5, (2.001, 29.13)),  # 1
        (9.312, 2.04, None),
        (0.0, 8.1, (1.92286, 20.88)),
        (0.0, 0.2, None),
        (12.455, 2.85, (1.61881, 63.85)),  # 5
        (-10.274, d6, None),
        (-71.265, 0.5, (1.85075, 40.16)),
        (4.512, 1.11, None),
        (24.488, 1.9, (1.84666, 23.78)),
        (-6.924, 0.5, (1.8061, 40.88)),  # 10
        (-1027.764, d11, None),
        (0.0, d12, None),  # 12: stop
        (6.161, 2.2, (1.61881, 63.85)),
        (-14.534, 2.33, None),
        (24.464, 0.5, (2.001, 29.13)),  # 15
        (4.1, 3.1, (1.51633, 64.14)),
        (-9.936, d17, None),
        (-16.401, 0.4, (1.8061, 40.92)),
        (7.156, d19, None),
        (10.527, 3.0, (1.53071, 55.69)),  # 20
        (-8.654, 1.98, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.91, None),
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
