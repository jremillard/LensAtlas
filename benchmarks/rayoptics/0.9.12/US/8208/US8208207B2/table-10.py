"""US8208207B2/table-10: zoom lens, 6 elements, 4.217 to 20.56 mm, f/3.6 to 5.95. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.217, 3.6, 49.5, 13.68, 2.851, 2.424),
    2: (9.0, 5.283, 24.5, 5.373, 7.6, 2.535),
    3: (20.56, 5.95, 11.2, 1.48, 19.574, 1.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 5.707e-04, -1.525e-05, 1.248e-08, 2.667e-09, 0.0),
    2: (0.0, -4.634e-04, -2.122e-05, 5.968e-06, -3.274e-07, 0.0),
    3: (0.0, -1.355e-03, -4.641e-05, 8.01e-06, -2.566e-07, 0.0),
    4: (0.0, -1.194e-03, -3.615e-05, 5.956e-06, -2.016e-07, 0.0),
    6: (0.0, -6.73e-04, -2.225e-04, 8.251e-06, 0.0, 0.0),
    7: (0.0, -1.562e-03, 1.088e-04, 0.0, 0.0, 0.0),
    8: (0.0, -2.957e-03, 1.223e-04, 9.61e-06, 0.0, 0.0),
    11: (0.0, 6.515e-04, -1.064e-04, 5.198e-06, -2.419e-07, 5.056e-09),
    12: (0.0, 1.279e-03, -1.416e-04, 5.339e-06, -1.463e-07, 2.063e-09),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (600.0, 0.65, (1.75501, 51.2)),  # 1
        (4.806, 1.485, None),
        (6.75, 1.428, (1.82115, 24.1)),
        (11.216, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.513, 1.646, (1.59201, 67)),
        (-15.784, 0.07, None),
        (3.881, 1.031, (1.58313, 59.5)),
        (7.454, 0.5, (2.001, 29.1)),
        (2.817, d10, None),  # 10
        (221.402, 1.436, (1.54358, 55.7)),
        (-10.303, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, 0.589993, None),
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
