"""US8699146B2/table-5: zoom lens, 9 elements, 5.1 to 49.46 mm, f/3.2 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d19, d23
    1: (5.1, 3.2, 39.5, 0.587, 12.616, 3.66, 4.155, 0.593293),
    2: (16.0, 4.8, 13.8, 11.499, 5.501, 12.331, 3.378, 0.595803),
    3: (49.46, 6.1, 4.5, 22.268, 1.0, 18.801, 1.98, 0.598193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.79e-04, -3.36e-05, 1.414e-06, -1.056e-07),
    10: (0.0, -3.184e-04, 7.217e-06, -1.672e-06, 0.0),
    12: (-1.0, -1.778e-04, 3.709e-05, -2.459e-05, 0.0),
    13: (0.0, 5.357e-05, -3.179e-04, 1.543e-05, 0.0),
    14: (0.0, 1.021e-03, -5.334e-04, 6.297e-05, 0.0),
    15: (0.0, 2.562e-03, -2.612e-04, 6.06e-05, 0.0),
    16: (0.0, 3.629e-04, -5.455e-05, 2.399e-06, -5.113e-08),
    17: (0.0, 6.367e-04, -9.717e-05, 4.576e-06, -7.296e-08),
    18: (0.0, 1.304e-04, -1.043e-05, 7.565e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d15, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.065, 0.9, (1.94594, 18)),  # 1
        (15.98, 0.54, None),
        (18.805, 2.936, (1.59282, 68.6)),
        (-301.798, d4, None),
        (339.395, 0.6, (1.83481, 42.7)),  # 5
        (6.038, 2.03, None),
        (178.633, 0.6, (1.618, 63.4)),
        (6.667, 0.1, None),
        (5.852, 1.85, (1.6355, 23.6)),
        (24.116, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (4.77, 1.95, (1.55332, 71.7)),
        (-12.33, 0.1, None),
        (13.982, 1.382, (1.60641, 27.2)),
        (4.47, d15, None),  # 15
        (22.022, 2.39, (1.54358, 55.7)),
        (-10.105, 0.07, None),
        (-9.48, 0.8, (1.60641, 27.2)),
        (-23.628, d19, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d23, None),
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
