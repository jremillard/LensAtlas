"""US9116335B2/example-7: zoom lens, 12 elements, 5.04 to 104.99 mm, f/3.22 to 6.36. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d24
    1: (5.04, 3.22, 34.06, 0.24, 19.95, 5.63, 2.12, 7.29),
    2: (29.32, 4.36, 7.53, 24.62, 2.59, 4.5, 3.08, 17.26),
    3: (104.99, 6.36, 2.11, 36.21, 0.1, 1.13, 29.58, 3.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.14446, -4.30587e-04, 1.02379e-05, -4.16173e-07, 1.81788e-08, -4.33929e-10),
    11: (-11.0632, -1.73479e-04, 1.47628e-06, 2.48821e-07, -5.79043e-09, -1.18708e-10),
    12: (0.435934, -9.99054e-04, -9.95838e-06, -2.84094e-07, -3.38893e-07, 5.2945e-08),
    13: (-23.3257, 2.61657e-04, 2.64226e-05, 9.10594e-06, -1.45053e-06, 1.75141e-07),
    15: (1.46252, 5.8998e-04, 9.99875e-05, -1.41772e-05, 4.5178e-07, 4.21404e-08),
    16: (0.696492, 2.53457e-03, -6.06921e-05, -1.90801e-06, -1.13544e-06, 8.28676e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.324, 0.65, (1.85146, 24)),  # 1
        (37.266, 3.0, (1.497, 81.5)),
        (-1428.064, 0.2, None),
        (33.602, 2.23, (1.6968, 55.5)),
        (107.379, d5, None),  # 5
        (55.404, 0.65, (1.6968, 55.5)),
        (6.552, 4.2, None),
        (-22.845, 0.5, (1.48749, 70.2)),
        (8.323, 0.2, None),
        (7.382, 2.1, (1.6355, 23.9)),  # 10
        (19.349, d11, None),
        (5.008, 1.5, (1.58313, 59.4)),
        (11.173, 0.58, None),
        (0.0, 0.0, None),  # 14: stop
        (13.416, 0.7, (1.60737, 27)),  # 15
        (5.444, 0.6, None),
        (7.508, 1.4, (1.51823, 58.9)),
        (31.719, 0.0, None),
        (0.0, d19, None),
        (-607.242, 1.0, (1.6, 60)),  # 20
        (-44.511, d21, None),
        (20.12, 1.85, (1.7725, 49.6)),
        (-19.678, 0.5, (1.80518, 25.4)),
        (742.217, d24, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 25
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
