"""US10295805B2/table-25: zoom lens, 16 elements, 11.25 to 17.7 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d21, d28
    1: (11.25, 2.9, 52.7, 13.885, 1.666, 10.394, 37.722311),
    2: (14.0, 2.9, 45.3, 8.026, 8.374, 6.033, 41.091244),
    3: (17.7, 2.9, 38.2, 2.822, 15.192, 1.483, 46.643701),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.874e-05, -1.158e-07, 3.322e-10, -5.358e-13, 3.883e-16),
    5: (-0.356, 7.396e-05, -4.141e-07, 2.135e-09, -6.792e-12, 0.0),
    27: (0.0, -7.407e-05, -3.939e-07, 2.197e-09, 8.97e-12, -2.774e-14),
    28: (0.0, -4.488e-05, -3.44e-07, 3.148e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (142.085, 2.8, (1.6935, 53.2)),  # 1
        (26.216, 6.167, None),
        (86.76, 1.7, (1.72916, 54.7)),
        (18.186, 0.2, (1.52972, 42.7)),
        (19.805, 8.746, None),  # 5
        (-40.482, 1.952, (1.81, 35.4)),
        (188.291, 1.5, None),
        (57.177, 8.426, (1.54154, 47)),
        (-15.395, 1.5, (1.82, 46.6)),
        (-35.964, d10, None),  # 10
        (68.53, 7.242, (1.5673, 42.8)),
        (-17.874, 1.3, (1.82, 46.3)),
        (-65.091, 0.2, None),
        (119.348, 2.106, (1.58733, 41.4)),
        (-198.635, 2.511, None),  # 15
        (297.62, 2.735, (1.497, 81.6)),
        (-43.21, d17, None),
        (0.0, 2.508, None),  # 18: stop
        (-41.613, 1.3, (1.804, 46.6)),
        (24.884, 3.8, (1.84666, 23.8)),  # 20
        (-726.885, d21, None),
        (22.286, 5.547, (1.43875, 95)),
        (-38.164, 0.124, None),
        (-97.229, 1.3, (1.84666, 23.8)),
        (31.047, 5.493, (1.497, 81.6)),  # 25
        (-31.242, 0.15, None),
        (37034.214, 1.449, (1.51633, 64.1)),
        (-135.641, d28, None),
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
