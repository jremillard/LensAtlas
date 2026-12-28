"""US10288856B2/example-4: zoom lens, 21 elements, 4.85 to 163.61 mm, f/1.8 to 4.06. RayOptics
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
    1: (4.85, 1.8, 33.41, 0.6, 58.83, 20.9, 6.16),
    2: (28.42, 3.02, 6.155, 39.71, 19.72, 8.43, 18.64),
    3: (163.61, 4.06, 1.085, 56.99, 2.45, 16.99, 10.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 5.50266e-05, -3.22177e-07, 1.92464e-10),
    19: (0.0, -1.35679e-05, 8.98349e-08, 0.0),
    20: (0.0, 4.54909e-05, 9.90974e-08, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d30):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-412.287, 1.46, (1.6968, 55.53)),  # 1
        (96.578, 11.13, (1.43875, 94.93)),
        (-118.104, 0.1, None),
        (216.765, 1.0, (1.72916, 54.68)),
        (66.024, 10.0, (1.43875, 94.93)),  # 5
        (-279.727, 2.24, None),
        (59.267, 6.81, (1.43875, 94.93)),
        (-79322.928, 0.1, None),
        (46.636, 5.24, (1.43875, 94.93)),
        (111.302, d10, None),  # 10
        (178.922, 1.0, (1.72903, 54.04)),
        (7.911, 5.25, None),
        (-11.247, 0.52, (1.43875, 94.93)),
        (22.453, 0.2, None),
        (18.603, 3.0, (1.801, 34.97)),  # 15
        (-47.413, 0.5, (1.43875, 94.93)),
        (69.982, d17, None),
        (0.0, 1.2, None),  # 18: stop
        (19.166, 5.0, (1.497, 81.54)),
        (-49.492, 0.2, None),  # 20
        (166.418, 0.7, (1.64, 60.08)),
        (19.364, 5.3, (1.43875, 94.93)),
        (-22.7, 0.2, None),
        (-239.609, 0.6, (1.64, 60.08)),
        (26.204, d25, None),  # 25
        (30.806, 2.8, (1.43875, 94.93)),
        (-60.03, 0.93, None),
        (34.012, 4.2, (1.43875, 94.93)),
        (-56.931, 0.6, (1.85478, 24.8)),
        (-190.812, d30, None),  # 30
        (26.599, 0.7, (1.64, 60.08)),
        (6.124, 2.8, (1.497, 81.54)),
        (38.579, 0.2, None),
        (16.596, 1.81, (1.64, 60.08)),
        (5.7, 3.5, (1.43875, 94.93)),  # 35
        (-28.707, 1.65, None),
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
