"""US10802249B2/embodiment-2: zoom lens, 12 elements, 24.72 to 82.99 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d2, d8, d13, d15, d18, d20, d24
    1: (24.72, 4.12, 41.19, 0.7, 29.39, 2.43, 4.5, 1.9, 11.24, 13.5),
    2: (44.55, 4.12, 25.9, 18.27, 11.54, 4.17, 2.76, 2.96, 10.17, 27.08),
    3: (82.99, 4.12, 14.61, 38.44, 2.19, 5.83, 1.1, 1.19, 11.95, 51.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.706e-07, -3.30664e-09, 8.10284e-12, -8.21623e-15),
    10: (0.0, -1.32652e-05, -3.3089e-08, 7.98028e-11, -1.14761e-12),
    11: (0.0, 2.53653e-05, -6.23597e-08, 1.5623e-10, -4.8082e-13),
    15: (0.0, 2.12233e-05, 4.34439e-08, -9.56978e-11, -1.80826e-13),
    22: (0.0, -5.39899e-06, 4.73439e-10, -2.94271e-11, -3.65857e-14),
}  # fmt: skip


def rows(d2, d8, d13, d15, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.104, 5.56, (1.59282, 68.6)),  # 1
        (458.385, d2, None),
        (80.59, 1.4, (1.85135, 40.1)),
        (17.527, 10.01, None),
        (-69.205, 1.0, (1.53775, 74.7)),  # 5
        (55.753, 0.55, None),
        (37.21, 4.09, (1.84666, 23.8)),
        (176.387, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (17.464, 7.51, (1.59201, 67)),  # 10
        (-40.412, 2.12, None),
        (-108.38, 0.8, (1.58267, 46.4)),
        (15.625, d13, None),
        (24.623, 4.89, (1.4971, 81.6)),
        (-33.199, d15, None),  # 15
        (-52.774, 4.22, (1.72916, 54.7)),
        (-14.579, 1.0, (2.00069, 25.5)),
        (-23.425, d18, None),
        (55.556, 0.8, (1.90043, 37.4)),
        (20.873, d20, None),  # 20
        (-25.21, 1.6, (1.62263, 58.2)),
        (-87.548, 0.15, None),
        (356.691, 4.32, (1.92286, 20.9)),
        (-58.359, d24, None),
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
