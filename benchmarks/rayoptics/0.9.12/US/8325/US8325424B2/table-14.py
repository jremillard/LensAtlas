"""US8325424B2/table-14: zoom lens, 8 elements, 5.147 to 29.096 mm, f/3.29 to 5.65. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1474, 3.29148, 39.6524, 0.5, 13.9561, 2.0691, 5.5569, 0.51916),
    2: (12.2494, 4.19974, None, 6.6544, 5.065, 6.3617, 6.0767, 0.485827),
    3: (29.0958, 5.64552, None, 14.2072, 1.45, 13.8957, 2.5544, 0.48694),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.10641e-05, 4.57255e-08, -8.67085e-10, 5.11073e-12),
    4: (0.0, 2.91216e-04, -3.21053e-06, 1.77359e-08, -2.2273e-11),
    5: (-4.07185, 2.40517e-03, -5.39975e-05, 1.54921e-06, -1.9802e-08),
    9: (-0.322033, -2.27689e-04, -5.46309e-06, 1.381e-06, 2.49143e-07),
    14: (0.0, -1.14847e-04, 1.94114e-05, -9.80977e-07, 1.87787e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.96612, 0.7, (2.0017, 20.6)),  # 1
        (22.83794, 2.8, (1.72916, 54.7)),
        (-69.62549, d3, None),
        (-22.07623, 0.9, (1.85976, 40.6)),
        (5.75481, 0.8642, None),  # 5
        (7.35601, 1.7, (1.94595, 18)),
        (15.40257, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.47675, 2.0, (1.85976, 40.6)),
        (-30.9288, 0.75, (1.84666, 23.8)),  # 10
        (3.86195, 0.65, None),
        (37.07756, 1.7, (1.883, 40.8)),
        (-13.24229, d13, None),
        (-53.65745, 1.75, (1.72916, 54.7)),
        (-10.92395, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
