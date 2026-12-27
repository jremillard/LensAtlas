"""US10185131B2/example-1: zoom lens, 7 elements, 14.79 to 42.52 mm, f/3.5 to 5.5. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (14.79, 3.5, 40.725, 15.39, 5.55, 3.25),
    2: (24.93, 4.6, None, 5.67, 4.28, 10.34),
    3: (42.52, 5.5, None, 0.7, 1.67, 25.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -5.74668e-05, -2.85515e-07, 0.0),
    6: (0.225, 9.81038e-05, -9.17744e-08, 0.0),
    11: (0.0, 5.10472e-06, 1.06606e-06, 0.0),
    13: (0.0, 6.39301e-06, 7.09436e-07, 0.0),
    14: (0.0, -3.88771e-05, 1.00042e-06, -4.58923e-09),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-551.041, 0.8, (1.80139, 45.45)),  # 1
        (13.15, 3.5, None),
        (15.705, 2.59, (1.63493, 23.9)),
        (33.11, d4, None),
        (11.433, 3.74, (1.7432, 49.34)),  # 5
        (-35.917, 1.0, None),
        (0.0, 1.0, None),  # 7: stop
        (-47.718, 0.8, (1.90366, 31.32)),
        (8.733, 4.0, (1.497, 81.61)),
        (-11.341, d10, None),  # 10
        (-37.072, 3.3, (1.63493, 23.9)),
        (-13.586, 2.5, None),
        (-8.492, 1.0, (1.53071, 55.69)),
        (67.596, d14, None),
        (0.0, 3.0, (1.51633, 64.14)),  # 15
        (0.0, 1.0, None),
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
