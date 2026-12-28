"""US8432618B2/embodiment-7: zoom lens, 11 elements, 4.75 to 82.696 mm, f/2.91 to 4.65. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7505, 2.91065, 38.8081, 0.6, 28.1468, 5.9425, 5.608, 0.919595),
    2: (30.0036, 3.70618, 6.8521, 21.6792, 4.3352, 6.5548, 13.3108, 0.899086),
    3: (82.6959, 4.65217, 2.4713, 29.6743, 2.1, 20.8569, 3.4829, 0.895793),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.10386e-05, -2.35652e-07, -6.02768e-09, 3.94995e-11),
    7: (0.0, 5.19819e-05, -2.33845e-06, 2.14138e-07, -4.61514e-09),
    15: (0.0, -5.19122e-04, -1.10512e-05, -6.86645e-07, 6.14679e-09),
    18: (0.0, -1.66174e-05, 1.73547e-06, -2.74789e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.53261, 1.15, (1.84666, 23.8)),  # 1
        (34.01776, 5.331, (1.497, 81.6)),
        (-403.8957, 0.15, None),
        (29.11513, 3.4, (1.72916, 54.7)),
        (70.83043, d5, None),  # 5
        (168.6911, 1.4, (1.8047, 41)),
        (7.33612, 4.0, None),
        (-33.00469, 0.8, (1.7725, 49.6)),
        (13.76154, 0.8363, None),
        (14.29715, 2.1, (1.92286, 20.9)),  # 10
        (194.0279, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.47544, 2.0, (1.497, 81.6)),
        (109.7792, 2.6, None),
        (13.86477, 1.7, (1.84924, 23.1)),  # 15
        (-19.65073, 0.45, (1.92286, 20.9)),
        (9.76275, d17, None),
        (16.28387, 2.9, (1.60602, 57.4)),
        (-14.64065, 0.55, (1.68893, 31.2)),
        (-53.81416, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
