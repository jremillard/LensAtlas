"""US12399352B2/example-2: zoom lens, 13 elements, 18.5 to 54.02 mm, f/4.12 to 6.48. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d12, d19, d21, d23, d25
    1: (18.5, 4.12, 48.65, 0.69, 29.53, 3.66, 2.96, 4.64, 6.84, 23.41),
    2: (31.67, 5.26, None, 9.3, 12.55, 4.49, 2.2, 5.41, 26.62, 19.49),
    3: (54.02, 6.48, None, 24.76, 0.36, 5.66, 0.84, 6.76, 39.18, 29.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 5.20682e-05, 5.88541e-07, 4.66887e-09, -5.97942e-11),
    23: (0.0, 4.72873e-05, 3.63857e-07, 4.3045e-09, -3.23834e-11),
}  # fmt: skip


def rows(d2, d10, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.137, 5.05, (1.62041, 60.3)),  # 1
        (181.038, d2, None),
        (92.646, 1.5, (1.8707, 40.7)),
        (18.435, 5.04, None),
        (53.487, 1.3, (1.7725, 49.6)),  # 5
        (20.012, 7.39, None),
        (-38.576, 1.2, (1.497, 81.6)),
        (66.841, 0.25, None),
        (38.597, 5.51, (1.91082, 35.3)),
        (-90.457, d10, None),  # 10
        (135.23, 2.47, (1.59282, 68.6)),
        (-104.831, d12, None),
        (0.0, 1.17, None),  # 13: stop
        (22.495, 1.0, (1.755, 52.3)),
        (14.326, 4.05, (1.55032, 75.5)),  # 15
        (-136.741, 0.97, None),
        (37.075, 3.53, (1.59282, 68.6)),
        (-17.869, 1.0, (1.883, 40.8)),
        (-62.442, d19, None),
        (40.861, 1.2, (1.8707, 40.7)),  # 20
        (16.342, d21, None),
        (-22.506, 2.5, (1.5311, 55.9)),
        (-17.759, d23, None),
        (-74.828, 4.73, (1.497, 81.6)),
        (-36.656, d25, None),  # 25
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
