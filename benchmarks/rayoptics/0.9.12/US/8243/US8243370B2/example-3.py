"""US8243370B2/example-3: zoom lens, 7 elements, 6.11 to 23.4 mm, f/2.06 to 5.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (6.11, 2.06, 33.67, 18.41, 4.7, 3.28),
    2: (14.71, 3.71, 17.45, 5.03, 14.68, 3.16),
    3: (23.4, 5.35, 11.18, 1.5, 24.65, 3.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -3.5438e-05, 9.12293e-07, -3.38114e-09, -3.29861e-11),
    2: (-2.43576, 6.7638e-04, -8.69639e-06, 1.94875e-07, -1.9648e-09),
    7: (-0.289275, -1.05883e-04, -1.41065e-06, 0.0, 0.0),
    8: (2140.84, 1.23606e-05, -7.3791e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10840.973, 1.3, (1.84954, 40.1)),  # 1
        (6.73, 2.55, None),
        (12.556, 2.05, (1.92286, 18.9)),
        (28.855, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.2, None),
        (7.319, 2.7, (1.76414, 49)),
        (377.634, 0.2, None),
        (8.272, 1.6, (1.883, 40.8)),
        (-168.841, 0.4, (2.00069, 25.5)),  # 10
        (4.735, 2.31, None),
        (21.643, 1.6, (1.883, 40.8)),
        (-1384.644, 0.6, None),
        (0.0, d14, None),
        (20.294, 1.8, (1.60311, 60.6)),  # 15
        (-83.433, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.6, None),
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
