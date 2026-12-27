"""US8189074B2/embodiment-25: zoom lens, 12 elements, 14.371 to 43.12 mm, f/3.6 to 5.75. RayOptics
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
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d8, d13, d17, d21
    1: (14.3706, 3.6007, 40.7813, 23.2602, 2.46, 2.8, 10.5352, 14.962468),
    2: (25.6936, 4.7006, None, 8.4145, 3.1905, 10.0335, 7.3384, 19.187244),
    3: (43.1199, 5.75075, None, 1.5391, 2.7596, 22.2951, 2.0, 23.425613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.90501e-05, 1.81313e-07, 1.44948e-09, -4.67024e-12),
    8: (0.0, 1.18002e-04, 5.03323e-07, 5.73806e-09, 3.80432e-11),
    19: (0.0, 1.82411e-05, 2.50638e-07, -6.17574e-09, 3.94938e-11),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.7758, 1.1, (1.82072, 44.3)),  # 1
        (12.9798, 5.9667, None),
        (-98.1644, 0.8, (1.8042, 46.5)),
        (26.0857, 0.15, None),
        (19.7217, 2.4473, (1.94595, 18)),  # 5
        (45.826, d6, None),
        (14.3768, 4.5, (1.805, 40.9)),
        (16.928, d8, None),
        (16.8037, 0.7, (1.92817, 21.8)),
        (9.2592, 0.01, (1.56732, 42.8)),  # 10
        (9.2592, 2.7438, (1.72918, 54.7)),
        (-65.9758, 0.6619, None),
        (0.0, d13, None),  # 13: stop
        (-43.9873, 0.6, (1.77203, 33.3)),
        (13.5821, 0.01, (1.56732, 42.8)),  # 15
        (13.5821, 1.9452, (1.84666, 23.8)),
        (42.6465, d17, None),
        (24.6556, 4.2209, (1.67212, 53.5)),
        (-16.8342, 2.3962, None),
        (-12.9218, 0.8, (1.75772, 51.1)),  # 20
        (-59.7117, d21, None),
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
