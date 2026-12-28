"""US10690896B2/example-1: zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.88. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d10, d16, d19, d23
    1: (18.5, 3.64, 40.3, 33.51, 6.23, 2.96, 1.7, 9.07, 43.860582),
    2: (35.0, 4.62, None, 11.32, 7.18, 2.0, 5.67, 5.1, 59.944811),
    3: (53.4, 5.88, None, 3.41, 7.4, 1.78, 9.57, 1.2, 75.84182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.43618e-05, 3.23919e-08, -6.25295e-11, 2.95784e-13),
    21: (-1.0, 2.4315e-05, -6.35221e-09, 2.2476e-10, -3.95108e-12),
}  # fmt: skip


def rows(d6, d8, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.72, 2.0, (1.58913, 61.22)),  # 1
        (18.88, 0.17, (1.56093, 36.64)),
        (17.05, 9.35, None),
        (240.48, 1.4, (1.62299, 58.12)),
        (17.63, 5.0, (1.84666, 23.8)),  # 5
        (32.74, d6, None),
        (164.19, 1.65, (1.48749, 70.31)),
        (-48.23, d8, None),
        (-30.49, 0.8, (1.7725, 49.62)),
        (-87.64, d10, None),  # 10
        (46.43, 3.05, (1.48749, 70.31)),
        (-31.99, 0.1, None),
        (25.5, 4.2, (1.48749, 70.31)),
        (-25.5, 0.8, (1.84666, 23.8)),
        (-60.79, 0.75, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-43.88, 2.27, (1.7552, 27.57)),
        (-13.9, 0.8, (1.70154, 41.02)),
        (38.98, d19, None),
        (81.93, 1.3, (1.52444, 56.21)),  # 20
        (91.62, 1.6, None),
        (-179.92, 2.3, (1.5168, 63.88)),
        (-21.95, d23, None),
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
