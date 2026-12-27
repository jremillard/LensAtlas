"""US8081253B2/example-5: zoom lens, 6 elements, 4.75 to 16.61 mm, f/2.89 to 5.99. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d13
    1: (4.75, 2.89, 39.49, 13.33, 2.3, 3.23),
    2: (7.5, 3.66, None, 7.67, 5.62, 2.65),
    3: (16.61, 5.99, None, 1.6, 14.12, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.312, -9.90285e-05, -3.85629e-06, 7.70198e-08, -3.18495e-09),
    6: (-1.917, 7.66948e-04, -1.21977e-04, -1.62327e-05, -6.92312e-06),
    7: (0.0, -9.09506e-04, -1.35015e-05, -6.43215e-05, 0.0),
    13: (-3.163, -6.05348e-04, 7.34462e-06, -1.16607e-07, 0.0),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (363.766, 0.75, (1.8061, 40.92)),  # 1
        (6.0, 2.04, None),
        (8.428, 1.28, (1.92286, 18.9)),
        (13.0, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.091, 1.54, (1.58313, 59.38)),
        (-13.846, 0.1, None),
        (5.213, 1.34, (1.92286, 18.9)),
        (2.64, d9, None),
        (-9.034, 0.8, (1.52542, 55.78)),  # 10
        (-11.0, 0.1, None),
        (-28.356, 1.69, (1.52542, 55.78)),
        (-6.084, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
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
