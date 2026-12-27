"""US10247928B2/example-3: zoom lens, 11 elements, 3.45 to 12.83 mm, f/1.86 to 3.92. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d22
    1: (3.45, 1.86, 47.595, 22.93, 1.0, 1.3, 3.36),
    2: (8.28, 3.1, None, 11.36, 3.28, 11.67, 2.28),
    3: (19.89, 4.36, None, 2.45, 12.22, 12.62, 1.3),
    4: (5.34, 2.42, None, 16.89, 1.78, 7.16, 2.76),
    5: (12.83, 3.92, None, 6.53, 6.25, 13.98, 1.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.27987e-04, 2.29887e-05, -2.50381e-07, 1.1038e-09),
    4: (0.0, -7.39446e-04, 2.69435e-05, -2.21961e-07, 0.0),
    10: (0.0, -8.41576e-05, 2.38072e-07, 0.0, 0.0),
    11: (0.0, 1.22495e-04, 0.0, 0.0, 0.0),
    21: (0.0, -4.44454e-04, 1.08826e-05, -2.50964e-07, 0.0),
    22: (0.0, 3.48192e-04, 5.54072e-06, -1.85546e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.027, 1.0, (1.7432, 49.34)),  # 1
        (8.213, 2.38, None),
        (16.042, 1.2, (1.7432, 49.34)),
        (10.142, 2.58, None),
        (-43.157, 0.5, (1.66672, 48.32)),  # 5
        (15.463, 0.3, None),
        (13.383, 2.01, (1.94595, 17.98)),
        (40.651, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (13.211, 2.1, (1.8061, 40.92)),  # 10
        (-29.319, 1.99, None),
        (100.204, 0.5, (1.84666, 23.78)),
        (8.271, 3.65, (1.497, 81.54)),
        (-10.835, d14, None),
        (-56.749, 0.5, (1.497, 81.54)),  # 15
        (10.099, d16, None),
        (9.853, 1.68, (1.72916, 54.68)),
        (29.167, 1.33, None),
        (-10.593, 0.5, (1.5927, 35.31)),
        (11.429, 0.78, None),  # 20
        (15.172, 3.36, (1.8061, 40.92)),
        (-7.758, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.53, None),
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
