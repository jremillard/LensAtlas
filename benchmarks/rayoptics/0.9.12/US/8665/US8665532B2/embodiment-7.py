"""US8665532B2/embodiment-7: zoom lens, 11 elements, 5.551 to 37.065 mm, f/3.41 to 6.43. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.5506, 3.40654, 37.3049, 0.33, 10.4477, 4.9562, 4.0491, 0.495281),
    2: (14.3299, 4.86979, None, 5.978, 4.9511, 11.9061, 3.1279, 0.462579),
    3: (37.065, 6.43021, None, 11.6037, 0.89, 18.5023, 2.5884, 0.456183),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 1.31901e-05, 3.03104e-08, 2.39305e-09, -1.6514e-10, 3.00698e-12, -1.79574e-14),
    6: (0.0, -1.18465e-04, 2.04281e-06, -4.24046e-06, 1.04803e-06, -8.7587e-08, 2.75614e-09),
    14: (0.0, -2.81173e-03, -1.57291e-04, 4.03746e-06, -2.73995e-06, 0.0, 0.0),
    18: (0.0, 3.72212e-04, 1.77316e-06, -1.07881e-06, 3.05834e-08, 0.0, 0.0),
    19: (0.0, 7.11115e-04, -3.57053e-05, 5.92606e-08, 1.72177e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.4606, 0.65, (1.84666, 23.8)),  # 1
        (11.391, 0.01, (1.56732, 42.8)),
        (11.391, 3.2741, (1.58332, 59.1)),
        (-184.1644, d4, None),
        (140.1415, 0.3, (1.52996, 55.8)),  # 5
        (4.678, 2.7841, None),
        (-11.1555, 0.3, (1.816, 46.6)),
        (16.4997, 0.5074, None),
        (12.7439, 0.9157, (1.92286, 20.9)),
        (0.0, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (4.2962, 2.4803, (1.497, 81.6)),
        (-19.0739, 0.1, None),
        (7.5703, 1.1822, (1.52996, 55.8)),
        (-46.6544, 0.01, (1.56732, 42.8)),  # 15
        (-46.6544, 0.4, (1.58387, 30.9)),
        (4.2324, d17, None),
        (18.7249, 1.4197, (1.52996, 55.8)),
        (-29.557, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
