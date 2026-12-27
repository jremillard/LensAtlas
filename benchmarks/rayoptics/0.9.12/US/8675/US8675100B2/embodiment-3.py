"""US8675100B2/embodiment-3: zoom lens, 13 elements, 4.65 to 70.5 mm, f/3.39 to 6.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d19, d21, d23, d25
    1: (4.65, 3.3903, 42.3265, 0.3, 18.4975, 1.8191, 3.1757, 6.4917, 2.7212, 0.479179),
    2: (18.6001, 4.68745, None, 13.2756, 5.6765, 0.3, 8.3407, 3.5318, 7.5786, 0.51122),
    3: (70.4998, 6.12369, None, 24.3919, 1.1483, 0.3, 11.9271, 7.9963, 3.5271, 0.458534),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -8.16586e-05, 4.93525e-07, -4.71059e-08, 6.04514e-10, 0.0),
    8: (0.0, -1.06644e-04, -1.32278e-05, 9.85494e-07, -4.27628e-08, 0.0),
    14: (0.0, -2.98911e-04, -2.76757e-05, 6.0574e-08, -2.69111e-07, 0.0),
    15: (0.0, 1.43528e-04, -5.06916e-05, -1.9411e-06, 0.0, 0.0),
    19: (0.0, 1.53349e-03, 9.73212e-05, 4.19851e-06, 1.71434e-08, 0.0),
    21: (0.0, 4.32105e-05, 8.58735e-06, -1.29261e-06, 5.75642e-08, 0.0),
    22: (0.0, -6.24838e-04, 4.67785e-05, -3.02859e-06, 9.39984e-08, -1.8668e-09),
    23: (0.0, -6.5883e-04, 2.9074e-05, -9.01156e-07, -8.78842e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.3467, 0.75, (1.84666, 23.8)),  # 1
        (30.6721, 0.01, (1.56732, 42.8)),
        (30.6721, 2.8196, (1.497, 81.6)),
        (-136.7907, 0.15, None),
        (23.7955, 1.8693, (1.72916, 54.7)),  # 5
        (58.2105, d6, None),
        (33.5586, 0.3, (1.85135, 40.1)),
        (5.3517, 3.4387, None),
        (-10.8251, 0.3, (1.713, 53.9)),
        (34.1737, 0.1699, None),  # 10
        (15.5761, 1.2673, (1.94595, 18)),
        (-503.6663, d12, None),
        (0.0, d13, None),  # 13: stop
        (5.2674, 3.1967, (1.52501, 70.3)),
        (-10.9232, 0.3, None),  # 15
        (-50.0, 0.837, (1.6968, 55.5)),
        (-11.8639, 0.01, (1.56732, 42.8)),
        (-11.8639, 0.4, (1.684, 31.3)),
        (15.9157, d19, None),
        (121.6268, 0.5, (1.684, 31.3)),  # 20
        (11.2593, d21, None),
        (10.7866, 2.2608, (1.52501, 70.3)),
        (-35.7606, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
