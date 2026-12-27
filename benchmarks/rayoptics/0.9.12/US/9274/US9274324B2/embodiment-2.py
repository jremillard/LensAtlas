"""US9274324B2/embodiment-2: zoom lens, 13 elements, 5.976 to 23.901 mm, f/1.44 to 2.28. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d23, d25
    1: (5.9757, 1.44221, 37.2339, 0.5, 19.9474, 4.268, 1.2804, 3.535053),
    2: (11.9349, 1.74828, None, 4.4699, 7.4873, 7.1562, 2.7091, 3.551472),
    3: (23.9013, 2.2775, None, 7.8973, 0.15, 14.6481, 3.2971, 3.519705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.54026e-05, 3.97336e-07, -2.54627e-09, 4.89705e-12),
    4: (0.0, -2.68846e-05, -8.56347e-08, 1.86289e-10, 1.95052e-10),
    9: (0.54397, -7.61924e-05, -6.53856e-07, 4.24068e-09, -9.15692e-11),
    17: (0.0, -1.91518e-04, -2.76028e-07, 1.96711e-08, 0.0),
    18: (0.0, -7.00488e-05, -4.07578e-07, 1.22831e-08, 1.75685e-10),
    19: (0.0, -5.9384e-05, 5.44141e-07, 0.0, 0.0),
    25: (0.0, -5.63299e-05, -7.13263e-07, 2.06193e-07, -5.49513e-10),
}  # fmt: skip


def rows(d2, d8, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.769, 4.567, (1.618, 63.4)),  # 1
        (101.98, d2, None),
        (75.519, 0.75, (1.73417, 52.8)),
        (8.365, 5.339, None),
        (-22.156, 1.0, (1.64347, 60)),  # 5
        (22.714, 0.15, None),
        (18.533, 1.877, (1.99, 19)),
        (48.21, d8, None),
        (13.319, 2.103, (1.93161, 26.3)),
        (421.968, 0.609, None),  # 10
        (11.64, 2.058, (1.71885, 54.4)),
        (166.583, 0.5, (1.97554, 19.2)),
        (9.267, 2.025, None),
        (0.0, 0.943, None),  # 14: stop
        (163.986, 1.0, (1.95594, 19.5)),  # 15
        (19.803, 0.854, None),
        (13.299, 2.555, (1.72082, 54.2)),
        (-20.32, d18, None),
        (51.026, 1.122, (1.883, 40.8)),
        (119.387, 0.15, None),  # 20
        (23.094, 0.5, (1.487, 82)),
        (10.718, 1.381, (1.95747, 22.3)),
        (20.511, d23, None),
        (16.24, 0.75, (1.6355, 23.9)),
        (12.702, d25, None),  # 25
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
