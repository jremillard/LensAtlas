"""US8446511B2/example-3: zoom lens, 11 elements, 14.286 to 40.646 mm, f/3.46 to 5.76. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d18, d21
    1: (14.28613, 3.4631, 40.1, 0.68512, 25.8878, 10.85526, 1.77452, 12.92301),
    2: (24.22181, 3.7093, None, 12.40038, 4.96713, 14.37143, 0.88219, 20.0277),
    3: (40.6461, 5.7579, None, 17.47148, 3.51471, 1.41718, 2.12217, 27.66855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.9265e-05, -6.2937e-09, 4.6374e-10, 0.0),
    11: (0.0, 3.2099e-05, -1.3503e-07, -3.0828e-09, 3.274e-11),
    13: (0.0, -1.4389e-04, -3.7673e-07, -1.0129e-09, 0.0),
    14: (0.0, 1.7473e-04, -1.1789e-06, 1.0866e-08, 0.0),
    21: (0.0, 1.1147e-07, 1.2507e-07, -6.9935e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.1725, 1.5, (1.94595, 17.98)),  # 1
        (64.2611, 4.5, (1.6968, 55.53)),
        (-35400.0, d3, None),
        (-1705.6554, 1.2, (1.79952, 42.22)),
        (14.8599, 5.3066, None),  # 5
        (46.5893, 1.1, (1.6935, 53.2)),
        (21.5202, 2.217, None),
        (24.747, 3.5, (1.84666, 23.78)),
        (92.1471, d9, None),
        (0.0, d10, None),  # 10: stop
        (17.8917, 2.4, (1.76802, 49.24)),
        (29.4476, 4.1144, None),
        (10.4931, 6.0, (1.497, 81.54)),
        (-16.518, 0.0826, None),
        (-52.074, 1.0, (1.8, 29.84)),  # 15
        (13.8317, 3.5271, None),
        (83.9594, 2.2, (1.7725, 49.6)),
        (-45.3905, d18, None),
        (42.5129, 1.0, (1.7725, 49.6)),
        (14.4299, 1.0, (1.63387, 23.38)),  # 20
        (21.7322, d21, None),
        (0.0, 4.2, (1.51633, 64.14)),
        (0.0, 1.914, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
