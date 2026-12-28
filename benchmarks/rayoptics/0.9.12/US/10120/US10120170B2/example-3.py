"""US10120170B2/example-3: zoom lens, 12 elements, 9.06 to 35.7 mm, f/1.85 to 2.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d18, d20, d22
    1: (9.06, 1.85, 35.52, 0.37, 12.59, 5.1, 1.94, 2.03, 5.63),
    2: (15.73, 2.54, 25.94, 4.13, 2.95, 5.98, 3.04, 3.48, 8.46),
    3: (35.7, 2.88, 12.46, 14.63, 0.7, 0.94, 8.33, 5.09, 6.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.78427e-05, 2.76169e-07, -1.51025e-08, 1.40169e-10),
    11: (0.0, -4.64998e-05, 8.46809e-08, 0.0, 0.0),
    12: (0.0, 1.88687e-05, 3.63173e-07, -4.92636e-09, 4.58148e-11),
    20: (0.0, 7.29286e-05, -8.35581e-08, -9.38328e-09, 7.56034e-11),
}  # fmt: skip


def rows(d3, d9, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.934, 0.85, (1.94595, 18)),  # 1
        (22.698, 3.67, (1.8042, 46.5)),
        (348.686, d3, None),
        (175.944, 0.67, (1.7725, 49.6)),
        (9.254, 4.41, None),  # 5
        (-21.749, 0.4, (1.76802, 49.2)),
        (63.771, 0.1, None),
        (25.588, 1.26, (1.95906, 17.5)),
        (168.719, d9, None),
        (0.0, d10, None),  # 10: stop
        (14.229, 2.65, (1.76802, 49.2)),
        (-55.682, 0.1, None),
        (11.636, 2.75, (1.83481, 42.7)),
        (133.91, 0.45, (1.85478, 24.8)),
        (7.809, 6.72, None),  # 15
        (22.304, 3.06, (1.497, 81.5)),
        (-11.703, 0.5, (1.83481, 42.7)),
        (-14.998, d18, None),
        (-17.579, 0.4, (1.61405, 55)),
        (97.749, d20, None),  # 20
        (14.27, 3.26, (1.59522, 67.7)),
        (49.886, d22, None),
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
