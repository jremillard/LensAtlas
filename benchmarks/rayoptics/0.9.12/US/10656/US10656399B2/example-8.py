"""US10656399B2/example-8: zoom lens, 19 elements, 4.85 to 242.44 mm, f/1.64 to 5.03. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d30
    1: (4.85, 1.64, 32.44, 0.6, 47.61, 19.13, 10.86),
    2: (28.43, 2.64, None, 32.7, 15.51, 9.54, 20.45),
    3: (242.44, 5.03, None, 46.07, 2.14, 26.46, 3.53),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.84705e-05, -3.53782e-07, 5.86186e-10),
    19: (0.0, -1.99519e-05, 1.14949e-07, 0.0),
    20: (0.0, 4.73315e-05, 1.07728e-07, 0.0),
    31: (0.0, -2.34219e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d30):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (569.979, 1.46, (1.7725, 49.6)),  # 1
        (75.985, 10.73, (1.43875, 94.93)),
        (-187.012, 0.6, None),
        (104.241, 1.0, (1.72916, 54.68)),
        (51.286, 8.25, (1.43875, 94.93)),  # 5
        (1012.541, 0.1, None),
        (54.835, 7.33, (1.43875, 94.93)),
        (1331.77, 0.1, None),
        (40.745, 5.79, (1.43875, 94.93)),
        (150.235, d10, None),  # 10
        (46.74, 1.1, (1.76802, 49.24)),
        (7.127, 4.5, None),
        (-14.834, 0.52, (1.755, 52.32)),
        (38.247, 0.46, None),
        (19.906, 3.0, (1.85478, 24.8)),  # 15
        (-33.296, 0.5, (1.72916, 54.68)),
        (160.36, d17, None),
        (0.0, 1.2, None),  # 18: stop
        (19.988, 4.0, (1.55332, 71.68)),
        (-34.874, 0.2, None),  # 20
        (2525.427, 0.7, (1.83481, 42.71)),
        (42.994, 3.5, (1.43875, 94.93)),
        (-22.122, 3.91, None),
        (-74.625, 0.6, (1.7725, 49.6)),
        (25.494, d25, None),  # 25
        (45.576, 2.6, (1.43875, 94.93)),
        (-26.761, 0.1, None),
        (20.252, 2.5, (1.43875, 94.93)),
        (-28.566, 0.6, (1.85025, 30.05)),
        (-59.7, d30, None),  # 30
        (23.83, 0.7, (1.883, 40.76)),
        (7.22, 3.0, (1.53172, 48.84)),
        (-73.609, 0.2, None),
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 35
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
