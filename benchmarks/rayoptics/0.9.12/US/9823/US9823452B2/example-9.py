"""US9823452B2/example-9: zoom lens, 10 elements, 14.27 to 41.08 mm, f/3.6 to 5.8. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d14, d20
    1: (14.27, 3.6, 40.845, 7.0, 10.16, 10.84, 1.0),
    2: (23.84, 4.5, None, 7.82, 4.04, 8.26, 11.61),
    3: (41.08, 5.8, None, 4.93, 1.0, 5.73, 28.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.87273e-06, -7.35826e-09, 1.36027e-09, 0.0),
    4: (0.0, -2.28093e-05, 0.0, 0.0, 0.0),
    9: (0.0, -5.55585e-05, 3.87032e-08, 0.0, 0.0),
    10: (0.225, 6.03921e-05, -5.912e-09, 0.0, 0.0),
    17: (0.0, -1.57432e-05, -5.18335e-07, 1.40203e-08, 0.0),
    18: (0.0, -1.91152e-05, -1.12919e-06, 1.74449e-08, 0.0),
    19: (0.0, 4.72418e-06, -8.53043e-07, 1.66384e-08, -1.25167e-10),
    20: (0.0, -5.41806e-06, -1.16285e-07, 9.74462e-10, 0.0),
}  # fmt: skip


def rows(d6, d8, d14, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.1, 1.8, (1.83481, 42.71)),  # 1
        (12.405, 4.96, None),
        (59.606, 1.5, (1.59201, 67.02)),
        (25.757, 1.3, None),
        (19.535, 2.3, (1.92286, 20.88)),  # 5
        (34.35, d6, None),
        (-17.018, 1.2, (1.7725, 49.6)),
        (-40.147, d8, None),
        (12.875, 2.8, (1.72903, 54.04)),
        (-36.095, 1.3, None),  # 10
        (0.0, 2.65, None),  # 11: stop
        (269.966, 1.0, (1.90366, 31.32)),
        (8.754, 3.48, (1.497, 81.54)),
        (-18.725, d14, None),
        (-413.167, 2.28, (1.84666, 23.78)),  # 15
        (-28.161, 1.15, None),
        (-22.828, 1.02, (1.53071, 55.69)),
        (-104.075, 2.7, None),
        (-16.557, 1.5, (1.55332, 71.68)),
        (-63.534, d20, None),  # 20
        (0.0, 2.5, (1.51633, 64.14)),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
