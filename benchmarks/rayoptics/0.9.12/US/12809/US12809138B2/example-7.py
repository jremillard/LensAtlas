"""US12809138B2/example-7: zoom lens, 11 elements, 20.6 to 39 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d17, d21
    1: (20.6, 4.1, 46.4, 18.11, 1.79, 2.0),
    2: (28.4, 4.1, None, 9.58, 1.0, 11.32),
    3: (39.0, 4.1, None, 1.05, 2.86, 18.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -5.16959e-05, -1.53463e-07, -3.31876e-09),
    17: (0.0, 3.33206e-05, -2.05294e-07, -1.88875e-09),
    20: (0.0, -3.57991e-05, -1.41049e-07, -1.54522e-09),
    21: (0.0, -4.36025e-05, -1.02183e-07, -4.60803e-10),
}  # fmt: skip


def rows(d7, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.5, None),  # 1
        (49.839, 1.4, (1.7725, 49.6)),
        (17.865, 9.7, None),
        (-74.024, 1.1, (1.59282, 68.6)),
        (26.453, 2.18, None),  # 5
        (28.144, 5.42, (1.8061, 33.3)),
        (155.531, d7, None),
        (24.363, 3.01, (1.72916, 54.7)),
        (133.32, 2.61, None),
        (0.0, 2.0, None),  # 10: stop
        (42.759, 1.0, (1.76634, 35.8)),
        (11.137, 5.77, (1.72916, 54.7)),
        (-107.618, 2.85, None),
        (-20.935, 1.0, (1.53172, 48.8)),
        (38.508, 0.15, None),  # 15
        (29.415, 7.0, (1.497, 81.5)),
        (-16.643, d17, None),
        (26.091, 0.8, (1.60342, 38)),
        (16.431, 9.3, None),
        (-50.394, 2.4, (1.5311, 55.9)),  # 20
        (-1001.831, d21, None),
        (-200.0, 3.26, (1.90065, 31.6)),
        (-61.168, 12.68, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
