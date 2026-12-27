"""US8004585B2/embodiment-18: zoom lens, 13 elements, 12.25 to 58.496 mm, f/3.52 to 5.79. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d17, d24
    1: (12.2497, 3.52073, 43.8136, 0.8, 15.75, 2.3871, 3.8361, 14.251994),
    2: (26.7697, 4.69668, None, 13.856, 6.638, 3.7055, 1.7097, 24.42028),
    3: (58.4965, 5.7891, None, 28.61, 1.5347, 4.0618, 1.1283, 35.648997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 4.0844e-05, 1.16725e-06, 1.00452e-08, 0.0, 0.0),
    13: (0.0, 6.23327e-05, 8.72583e-07, 1.27905e-08, 0.0, 0.0),
    15: (0.00749904, 2.87864e-07, -7.57882e-07, 1.85991e-08, -5.34654e-10, 0.0),
    20: (0.0, -1.32368e-04, -1.96725e-06, 1.78704e-08, -3.79119e-12, -1.04689e-11),
}  # fmt: skip


def rows(d5, d11, d13, d17, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.8449, 1.2, (1.84666, 23.8)),  # 1
        (36.5199, 3.6476, (1.62299, 58.1)),
        (79.0043, 0.1, None),
        (41.5211, 3.7275, (1.72916, 54.7)),
        (127.0006, d5, None),  # 5
        (47.4868, 0.7, (1.883, 40.8)),
        (9.2129, 5.1979, None),
        (-36.3151, 0.7, (1.713, 53.9)),
        (22.5495, 0.6602, None),
        (17.6537, 2.1366, (1.92286, 20.9)),  # 10
        (70.5091, d11, None),
        (49.2019, 1.5759, (1.62299, 58.1)),
        (-25.6617, d13, None),
        (0.0, 0.8, None),  # 14: stop
        (8.9895, 3.7358, (1.60602, 57.4)),  # 15
        (-23.0464, 0.6011, (1.80611, 40.7)),
        (10.7968, d17, None),
        (15.2392, 2.9598, (1.5168, 64.2)),
        (-16.5307, 0.4745, None),
        (-319.441, 1.1, (1.84666, 23.8)),  # 20
        (14.2931, 2.6353, None),
        (20.4679, 3.8261, (1.6727, 32.2)),
        (-17.4461, 0.7, (1.8042, 46.5)),
        (0.0, d24, None),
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
