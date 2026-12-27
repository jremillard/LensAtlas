"""US12809138B2/example-10: zoom lens, 11 elements, 20.92 to 39.31 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d20
    1: (20.92, 4.1, 45.96, 17.87, 2.47, 1.69),
    2: (28.94, 4.1, None, 9.33, 0.8, 11.9),
    3: (39.31, 4.1, None, 0.8, 1.28, 19.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -2.76672e-05, -3.81028e-08, 1.77147e-09),
    16: (0.0, 8.66431e-05, -1.50654e-07, 3.16848e-09),
    19: (0.0, -2.504e-05, -1.73349e-07, -1.30647e-09),
    20: (0.0, -4.36025e-05, -1.02183e-07, -4.60803e-10),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.644, 1.3, (1.72916, 54.7)),  # 1
        (17.764, 8.77, None),
        (-70.406, 1.2, (1.53775, 74.7)),
        (25.301, 2.36, None),
        (25.884, 4.26, (1.62588, 35.7)),  # 5
        (209.726, d6, None),
        (25.792, 2.12, (1.59522, 67.7)),
        (539.599, 5.57, None),
        (0.0, 0.88, None),  # 9: stop
        (59.108, 1.0, (1.69895, 30.1)),  # 10
        (19.64, 2.76, (1.72916, 54.7)),
        (-88.41, 2.69, None),
        (-18.122, 1.01, (1.54072, 47.2)),
        (71.719, 2.69, None),
        (23.626, 4.9, (1.43875, 94.7)),  # 15
        (-14.207, d16, None),
        (24.461, 1.0, (1.51633, 64.1)),
        (15.091, 9.99, None),
        (-51.36, 2.0, (1.5311, 55.9)),
        (199.736, d20, None),  # 20
        (-991.849, 2.03, (2.0509, 26.9)),
        (-167.475, 12.67, None),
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
