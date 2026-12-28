"""US10690896B2/example-3: zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.64 to 5.88. RayOptics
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
    1: (18.5, 3.64, 40.295, 33.91, 5.54, 2.36, 1.7, 9.61, 43.816166),
    2: (35.0, 4.6, None, 11.51, 6.25, 1.94, 5.75, 5.26, 59.611991),
    3: (53.4, 5.88, None, 3.67, 6.51, 1.78, 9.71, 1.2, 75.453191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 9.56997e-06, 2.46213e-08, -3.67381e-11, 1.68777e-13),
    21: (-1.0, 2.66274e-05, 2.95181e-08, -8.46694e-11, -4.35134e-12),
}  # fmt: skip


def rows(d6, d8, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (79.69, 2.0, (1.58913, 61.22)),  # 1
        (20.75, 0.17, (1.56093, 36.64)),
        (19.0, 9.65, None),
        (416.05, 1.4, (1.60311, 60.69)),
        (17.31, 5.19, (1.84666, 23.8)),  # 5
        (28.95, d6, None),
        (-396.42, 1.63, (1.48749, 70.31)),
        (-34.31, d8, None),
        (-24.55, 0.8, (1.7725, 49.62)),
        (-67.66, d10, None),  # 10
        (53.51, 2.86, (1.60311, 60.69)),
        (-36.03, 0.1, None),
        (26.08, 4.26, (1.48749, 70.31)),
        (-23.14, 0.8, (1.84666, 23.8)),
        (-52.27, 0.75, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-45.51, 2.28, (1.84666, 23.8)),
        (-14.24, 0.8, (1.7495, 35.25)),
        (41.61, d19, None),
        (100.0, 1.3, (1.52444, 56.21)),  # 20
        (97.03, 1.55, None),
        (-306.68, 2.44, (1.48749, 70.31)),
        (-21.59, d23, None),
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
