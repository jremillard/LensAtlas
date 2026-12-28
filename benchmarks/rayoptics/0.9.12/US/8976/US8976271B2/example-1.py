"""US8976271B2/example-1: zoom lens, 14 elements, 3.86 to 215 mm, f/2.87 to 7.07. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (3.86, 2.87, 40.81, 0.78, 31.87, 19.63, 2.16, 5.84, 8.05),
    2: (10.55, 4.0, 20.17, 12.45, 8.46, 14.65, 1.7, 12.92, 13.16),
    3: (78.7, 6.0, 2.82, 57.11, 4.52, 2.19, 4.11, 10.83, 26.79),
    4: (215.0, 7.07, 0.95, 66.09, 1.5, 1.5, 4.45, 32.8, 7.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-2.43594, 7.98678e-05, -2.91092e-07, 5.25522e-09, -3.88944e-11),
    16: (-18956000000.0, 2.31285e-05, 2.2854e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.138, 1.8, (1.72047, 34.7)),  # 1
        (46.882, 5.4, (1.497, 81.5)),
        (-948.171, 0.18, None),
        (51.472, 3.98, (1.59282, 68.6)),
        (280.538, d5, None),  # 5
        (142.905, 0.95, (1.883, 40.8)),
        (9.034, 3.87, None),
        (416.426, 0.8, (1.804, 46.6)),
        (19.874, 1.93, None),
        (-96.523, 0.7, (1.804, 46.6)),  # 10
        (62.894, 0.2, None),
        (19.599, 1.99, (1.94595, 18)),
        (111.949, d13, None),
        (0.0, d14, None),  # 14: stop
        (12.947, 3.32, (1.55332, 71.7)),  # 15
        (-54226.283, 0.2, None),
        (13.679, 2.52, (1.43875, 94.9)),
        (-123.194, 0.33, None),
        (17.754, 0.6, (1.834, 37.2)),
        (9.366, d20, None),  # 20
        (21.048, 0.7, (1.90366, 31.3)),
        (9.01, 2.66, (1.58144, 40.8)),
        (60.714, d23, None),
        (21.195, 2.14, (1.497, 81.5)),
        (-53.651, 0.6, (2.00069, 25.5)),  # 25
        (-104.874, d26, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 0.47, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.52, None),  # 30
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
