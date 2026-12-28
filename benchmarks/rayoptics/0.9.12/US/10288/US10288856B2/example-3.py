"""US10288856B2/example-3: zoom lens, 21 elements, 4.85 to 147.13 mm, f/1.78 to 4.09. RayOptics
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
    1: (4.85, 1.78, 33.51, 0.6, 58.57, 20.91, 6.02),
    2: (28.43, 3.01, 6.155, 39.69, 19.48, 8.59, 18.34),
    3: (147.13, 4.09, 1.205, 56.35, 2.82, 13.19, 13.74),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.62498e-05, -2.53865e-07, 2.41119e-10),
    19: (0.0, -1.53343e-05, 8.35335e-08, 0.0),
    20: (0.0, 4.45034e-05, 9.69499e-08, 0.0),
}  # fmt: skip


def rows(d10, d17, d25, d30):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-409.623, 1.46, (1.6968, 55.53)),  # 1
        (94.731, 11.53, (1.43875, 94.93)),
        (-118.168, 0.1, None),
        (231.902, 1.0, (1.72916, 54.68)),
        (67.028, 10.0, (1.43875, 94.93)),  # 5
        (-258.268, 1.95, None),
        (59.126, 6.91, (1.43875, 94.93)),
        (-2459.069, 0.1, None),
        (46.889, 5.24, (1.43875, 94.93)),
        (106.984, d10, None),  # 10
        (241.092, 1.0, (1.72903, 54.04)),
        (8.321, 5.25, None),
        (-12.183, 0.52, (1.43875, 94.93)),
        (15.095, 3.0, (1.801, 34.97)),
        (-68.951, 0.58, None),  # 15
        (-28.253, 0.5, (1.43875, 94.93)),
        (-442.19, d17, None),
        (0.0, 1.2, None),  # 18: stop
        (18.785, 5.0, (1.497, 81.54)),
        (-51.419, 0.2, None),  # 20
        (225.849, 0.7, (1.64, 60.08)),
        (19.679, 5.3, (1.43875, 94.93)),
        (-22.623, 0.2, None),
        (-503.333, 0.6, (1.64, 60.08)),
        (25.661, d25, None),  # 25
        (31.363, 2.8, (1.43875, 94.93)),
        (-56.351, 0.53, None),
        (27.965, 4.2, (1.43875, 94.93)),
        (-95.094, 0.6, (1.85478, 24.8)),
        (560.167, d30, None),  # 30
        (38.513, 0.7, (1.64, 60.08)),
        (6.312, 2.8, (1.497, 81.54)),
        (66.295, 0.2, None),
        (16.138, 1.81, (1.64, 60.08)),
        (5.7, 3.5, (1.43875, 94.93)),  # 35
        (-27.696, 1.88, None),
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
