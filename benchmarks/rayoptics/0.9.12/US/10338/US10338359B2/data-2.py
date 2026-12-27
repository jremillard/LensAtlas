"""US10338359B2/data-2: zoom lens, 14 elements, 3.83 to 168.13 mm, f/1.73 to 5.14. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d17, d22, d24
    1: (3.83, 1.73, 41.0, 0.52, 33.63, 5.61, 1.39, 2.07, 4.11),
    2: (38.73, 2.97, None, 27.19, 6.96, 2.66, 0.77, 7.17, 2.57),
    3: (168.13, 5.14, None, 33.04, 1.11, 0.66, 2.02, 1.87, 8.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (-0.771248, -2.09334e-05, -2.3203e-07, -1.6999e-09, -1.38448e-11),
    17: (0.0, 5.46054e-05, -4.79822e-07, 2.68075e-10, 0.0),
    21: (-0.449533, -9.73472e-05, -2.95376e-06, -5.87818e-08, 1.57735e-09),
    22: (0.0, -2.91512e-06, -4.21269e-06, 6.53932e-09, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.363, 1.4, (1.85478, 24.8)),  # 1
        (39.383, 5.61, (1.497, 81.5)),
        (264.287, 0.15, None),
        (42.131, 3.48, (1.59522, 67.7)),
        (184.272, 0.1, None),  # 5
        (34.209, 2.78, (1.59522, 67.7)),
        (68.015, d7, None),
        (62.33, 0.65, (2.001, 29.1)),
        (7.085, 4.63, None),
        (-23.745, 1.95, (1.95906, 17.5)),  # 10
        (-9.79, 0.45, (1.883, 40.8)),
        (30.14, 0.09, None),
        (15.695, 1.2, (1.92286, 18.9)),
        (35.702, d14, None),
        (0.0, d15, None),  # 15: stop
        (12.672, 5.08, (1.6935, 53.2)),
        (-29.444, d17, None),
        (10.161, 2.58, (1.48749, 70.2)),
        (105.544, 0.5, (2.001, 29.1)),
        (7.139, 2.27, None),  # 20
        (9.111, 3.66, (1.55332, 71.7)),
        (-12.79, d22, None),
        (-242.373, 0.4, (1.91082, 35.3)),
        (6.669, d24, None),
        (12.126, 2.64, (1.60342, 38)),  # 25
        (-14.973, 2.68, None),
        (0.0, 2.0, (1.51633, 64.1)),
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
