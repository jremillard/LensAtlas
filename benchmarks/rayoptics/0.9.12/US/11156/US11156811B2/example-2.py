"""US11156811B2/example-2: zoom lens, 21 elements, 24.72 to 232.8 mm, f/4.12 to 6.41. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d31, d34, d37
    1: (24.72, 4.12, 37.55, 1.34, 22.25, 8.46, 3.73, 15.54, 15.78),
    2: (85.0, 5.66, 14.28, 32.74, 8.64, 3.21, 4.64, 14.63, 45.06),
    3: (232.8, 6.41, 5.31, 59.28, 2.35, 1.0, 1.5, 17.77, 57.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -3.69428e-06, -1.81514e-07, 1.12707e-09, -1.37724e-11, 4.19334e-14),
    26: (0.0, 2.68822e-05, -1.85641e-07, 9.59349e-10, -1.18429e-11, 3.67346e-14),
}  # fmt: skip


def rows(d5, d13, d24, d31, d34, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.399, 1.85, (1.90366, 31.3)),  # 1
        (68.561, 8.49, (1.497, 81.5)),
        (-730.653, 0.15, None),
        (68.792, 6.48, (1.618, 63.4)),
        (664.437, d5, None),  # 5
        (243.528, 1.28, (1.8515, 40.8)),
        (20.583, 4.73, None),
        (-56.381, 1.09, (1.8515, 40.8)),
        (45.818, 0.46, None),
        (35.871, 4.51, (1.92286, 20.9)),  # 10
        (-61.247, 0.84, None),
        (-32.368, 1.03, (1.7725, 49.6)),
        (821.472, d13, None),
        (0.0, 0.35, None),  # 14: stop
        (27.034, 3.05, (1.76182, 26.5)),  # 15
        (-852.68, 0.15, None),
        (19.84, 3.53, (1.58144, 40.8)),
        (0.0, 0.82, (2.001, 29.1)),
        (20.522, 2.7, None),
        (35.803, 0.8, (2.00069, 25.5)),  # 20
        (18.888, 3.99, (1.72, 43.7)),
        (-63.451, 2.27, None),
        (-26.036, 0.8, (2.001, 29.1)),
        (-164.761, d24, None),
        (45.628, 2.42, (1.5311, 55.9)),  # 25
        (246.555, 0.9, None),
        (-170.519, 1.25, (1.85478, 24.8)),
        (170.589, 5.53, (1.59282, 68.6)),
        (-26.647, 0.15, None),
        (45.538, 6.19, (1.497, 81.5)),  # 30
        (-45.788, d31, None),
        (93.245, 1.81, (1.80518, 25.4)),
        (304.63, 1.1, (1.63854, 55.4)),
        (23.508, d34, None),
        (-53.59, 1.28, (1.83481, 42.7)),  # 35
        (53.854, 4.88, (1.84666, 23.8)),
        (-109.597, d37, None),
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
