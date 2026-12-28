"""US8625204B2/example-5: zoom lens, 7 elements, 5.12 to 38.8 mm, f/3.6 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15
    1: (5.12, 3.6, 33.07, 1.34, 18.06, 6.59, 2.93),
    2: (15.09, 4.73, 14.4, 9.84, 4.29, 5.85, 8.49),
    3: (38.8, 5.77, 5.7, 21.47, 0.95, 13.48, 5.95),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    4: (0.0, 0.0, 0.0, 0.0, -4.29818e-07, 0.0, -1.13517e-08, 0.0, 3.66708e-10, 0.0, 0.0),
    5: (-0.49276, -2.16559e-04, 3.53753e-05, -8.30673e-05, 1.44243e-05, 0.0, -1.80771e-07, 0.0, -2.63647e-08, 0.0, 7.54152e-10),
    9: (-0.794622, 0.0, -4.84231e-04, 0.0, -4.57848e-05, 0.0, 2.39707e-06, 0.0, -1.24997e-06, 0.0, 0.0),
    10: (0.0, 0.0, -5.05197e-05, 0.0, -2.85175e-05, 0.0, -9.18773e-06, 0.0, 0.0, 0.0, 0.0),
    14: (-0.207258, -4.3693e-04, 1.70319e-04, 0.0, -1.94233e-06, 0.0, 6.77357e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -1.04916e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.731, 3.08, (1.7725, 49.6)),  # 1
        (-44.5, 0.7, (2.00069, 25.5)),
        (-660.947, d3, None),
        (-40.853, 1.2, (1.85135, 40.1)),
        (5.213, 1.72, None),  # 5
        (8.896, 1.75, (2.14352, 17.8)),
        (14.622, d7, None),
        (0.0, 0.0, None),
        (5.374, 1.85, (1.58313, 59.4)),
        (-14.96, 0.4, None),  # 10
        (0.0, 0.45, None),  # 11: stop
        (6.054, 0.85, (2.10205, 16.8)),
        (3.81, d13, None),
        (15.137, 1.37, (1.6935, 53.2)),
        (-189.659, d15, None),  # 15
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.51, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
