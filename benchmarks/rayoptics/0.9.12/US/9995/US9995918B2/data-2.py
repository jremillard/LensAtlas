"""US9995918B2/data-2: zoom lens, 14 elements, 56.8 to 241.2 mm, f/4.16 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d21, d25, d27
    1: (56.8, 4.16, 13.52, 5.41, 31.63, 19.88, 4.1, 9.3, 39.68),
    2: (133.0, 5.18, 5.86, 40.62, 14.21, 13.27, 3.27, 10.13, 63.72),
    3: (241.2, 5.88, 3.24, 60.36, 1.5, 12.89, 2.03, 11.37, 76.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.28852e-09, -7.18541e-10, -1.0393e-12, -2.52055e-16, 1.95339e-18),
    4: (0.0, 1.17029e-06, 1.30889e-10, -1.52389e-12, -1.90898e-15, 5.52736e-18),
    20: (0.0, -3.09458e-06, -2.96795e-10, -1.17099e-10, 2.33552e-13, 1.96595e-15),
    26: (0.0, 1.72262e-07, -5.38878e-09, 1.59563e-09, -1.50506e-11, 2.97817e-14),
    27: (0.0, 2.0819e-07, 7.77213e-09, 6.48847e-10, 1.17877e-12, -5.99422e-14),
}  # fmt: skip


def rows(d4, d9, d15, d21, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.111, 7.55, (1.48749, 70.2)),  # 1
        (-217.75, 0.2, None),
        (107.076, 2.5, (1.58306, 30.2)),
        (51.047, d4, None),
        (393.995, 1.0, (1.7495, 35.3)),  # 5
        (18.914, 2.6, (1.92286, 18.9)),
        (32.919, 3.06, None),
        (-30.459, 0.8, (1.58913, 61.1)),
        (-130.959, d9, None),
        (-1915.736, 2.54, (1.804, 46.6)),  # 10
        (-51.903, 0.2, None),
        (28.596, 4.8, (1.497, 81.5)),
        (-63.009, 1.0, (1.91082, 35.3)),
        (128.891, 4.14, None),
        (0.0, d15, None),  # 15: stop
        (-125.242, 1.29, (1.8229, 25.7)),
        (42.902, 0.24, None),
        (56.91, 3.11, (1.72342, 38)),
        (-53.334, 0.68, None),
        (25.213, 2.98, (1.58313, 59.4)),  # 20
        (307.091, d21, None),
        (-204.121, 1.49, (1.84666, 23.8)),
        (-55.303, 2.0, None),
        (-71.071, 0.7, (1.804, 46.6)),
        (25.122, d25, None),  # 25
        (44.821, 2.09, (1.58306, 30.2)),
        (143.03, d27, None),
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
