"""US11221463B2/example-1: zoom lens, 13 elements, 8.16 to 24.5 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.285, 26.79, 25.95, 1.0),
    2: (14.14, 4.08, None, 9.05, 15.6, 15.12),
    3: (24.5, 4.08, None, 2.0, 5.8, 36.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.60952e-05, -5.33431e-08, -9.2187e-11, 0.0),
    4: (-0.721, 1.53147e-05, 8.82411e-08, -1.45622e-09, 1.91847e-12),
    8: (0.0, 1.9555e-06, 2.23755e-07, 0.0, 0.0),
    9: (0.0, 1.17203e-05, 2.46583e-07, 0.0, 0.0),
    16: (0.0, -5.12474e-05, -3.39368e-08, -5.78608e-11, 0.0),
    20: (0.0, 1.6543e-05, -7.13193e-08, 0.0, 0.0),
    21: (0.0, 3.54655e-05, -1.23803e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.324, 2.4, (1.7725, 49.6)),  # 1
        (21.5, 2.0, None),
        (21.782, 2.5, (1.7432, 49.34)),
        (10.845, 13.11, None),
        (-168.644, 1.8, (1.437, 95.1)),  # 5
        (22.385, 5.92, (1.90043, 37.37)),
        (58.041, d7, None),
        (32.39, 3.7, (1.497, 81.54)),
        (190.525, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (16.64, 4.28, (1.55032, 75.5)),
        (-178.311, 0.94, None),
        (21.892, 3.66, (1.437, 95.1)),
        (-38.206, 1.0, (1.755, 52.32)),
        (20.718, 1.5, None),  # 15
        (39.654, 3.75, (1.497, 81.61)),
        (-14.487, 0.9, (1.816, 46.62)),
        (18.375, 3.5, (1.53172, 48.84)),
        (-16.268, d19, None),
        (83.001, 5.22, (1.4971, 81.56)),  # 20
        (-24.439, 1.0, None),
        (-24.608, 0.8, (2.001, 29.13)),
        (-38.147, 15.98, None),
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
