"""US8085475B2/example-5: zoom lens, 15 elements, 7.201 to 13.603 mm, f/4.05. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d13, d21, d23, d27
    1: (7.2007, 4.05157, 59.0196, 20.5242, 3.0469, 1.9738, 4.4326, 15.36971),
    2: (9.8948, 4.05172, None, 9.1837, 2.6786, 2.0576, 7.9743, 15.681762),
    3: (13.6032, 4.05114, None, 1.4783, 1.4085, 1.7, 14.0205, 15.435588),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -4.43286e-05, -1.05536e-07, -2.37863e-09, 1.94014e-11, -8.16832e-14),
    12: (0.0, -3.18703e-07, -1.05633e-06, -1.7565e-08, 0.0, 0.0),
    27: (0.0, 6.73656e-05, 4.76084e-07, -6.30642e-09, 5.53166e-11, 0.0),
}  # fmt: skip


def rows(d9, d13, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.5323, 2.0, (1.8042, 46.5)),  # 1
        (20.5, 5.2992, None),
        (24.9313, 1.8, (1.8042, 46.5)),
        (16.0, 6.7733, None),
        (30.0336, 1.9336, (1.8047, 41)),  # 5
        (14.1996, 6.8346, None),
        (-81.8075, 1.2955, (1.497, 81.6)),
        (29.3144, 4.0667, (1.8061, 33.3)),
        (213.2632, d9, None),
        (19.0572, 0.7, (1.72623, 54.8)),  # 10
        (6.9371, 3.429, (1.63182, 34.7)),
        (696.4868, 1.3557, None),
        (0.0, d13, None),  # 13: stop
        (-631.4452, 0.7, (1.84666, 23.8)),
        (17.4173, 2.506, (1.53594, 50.3)),  # 15
        (-12.2109, 1.0213, None),
        (-7.3879, 0.8, (1.51742, 52.1)),
        (24.3443, 4.3993, (1.497, 81.6)),
        (-10.5045, 0.2, None),
        (55.108, 3.0071, (1.497, 81.6)),  # 20
        (-19.5741, d21, None),
        (40.6047, 1.0, (1.58144, 40.9)),
        (23.9604, d23, None),
        (233.5582, 1.0, (1.80518, 25.5)),
        (34.1109, 0.77, None),  # 25
        (79.4318, 2.3208, (1.525, 70.3)),
        (-28.6784, d27, None),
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
