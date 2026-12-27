"""US9823452B2/example-5: zoom lens, 11 elements, 14.28 to 41.18 mm, f/3.5 to 5.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d8, d17, d21
    1: (14.28, 3.5, 40.715, 6.51, 12.17, 10.11, 1.0),
    2: (24.29, 4.0, None, 6.21, 5.11, 6.12, 14.0),
    3: (41.18, 5.3, None, 4.88, 1.0, 4.65, 32.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.07303e-04, -3.20667e-07, 2.39609e-09, 0.0),
    4: (0.0, 1.39527e-04, -6.16173e-07, 2.49705e-09, -3.45905e-11),
    9: (0.0, 1.5598e-06, 1.78197e-07, -3.06591e-09, 0.0),
    10: (0.225, 1.93346e-05, 1.9151e-07, -3.33733e-09, 0.0),
    20: (0.0, 9.92179e-05, 1.35047e-07, 2.28183e-09, 0.0),
    21: (0.0, 4.4548e-05, -1.69796e-07, 1.99574e-09, 0.0),
}  # fmt: skip


def rows(d6, d8, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.216, 1.8, (1.7725, 49.6)),  # 1
        (11.07, 4.9, None),
        (203.022, 1.6, (1.55332, 71.68)),
        (93.893, 1.16, None),
        (25.426, 2.3, (1.84666, 23.78)),  # 5
        (146.645, d6, None),
        (-16.572, 1.2, (1.80139, 45.45)),
        (-45.357, d8, None),
        (24.846, 2.31, (1.72903, 54.04)),
        (-39.549, 1.0, None),  # 10
        (0.0, 5.0, None),  # 11: stop
        (33.616, 4.0, (1.497, 81.54)),
        (-14.355, 1.65, (1.90366, 31.32)),
        (-41.305, 2.96, None),
        (129.146, 1.8, (1.91082, 35.25)),  # 15
        (12.853, 4.67, (1.55332, 71.68)),
        (-28.704, d17, None),
        (137.351, 3.4, (1.84666, 23.78)),
        (-31.007, 4.19, None),
        (-13.75, 1.5, (1.62263, 58.16)),  # 20
        (-2327.054, d21, None),
        (0.0, 3.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
