"""US8081253B2/example-2: zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.69 to 6.22. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (5.08, 2.69, 39.145, 12.17, 2.6, 3.43),
    2: (8.03, 3.49, None, 7.34, 6.63, 2.64),
    3: (19.71, 6.22, None, 1.3, 18.43, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.6521e-04, -1.84232e-05, 1.54796e-07, 0.0),
    2: (0.775, 6.83359e-04, -1.28637e-05, 2.06468e-07, -3.45662e-08),
    6: (-1.904, 1.02323e-03, 5.25597e-07, -4.66818e-06, -7.03594e-08),
    7: (0.0, 2.16799e-04, 2.80625e-05, -7.06696e-06, 0.0),
    11: (0.0, -1.21144e-03, 4.31564e-05, 0.0, 0.0),
    14: (-1.253, -7.50374e-04, 2.86564e-05, -3.30381e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-28.624, 0.8, (1.8061, 40.92)),  # 1
        (7.102, 1.51, None),
        (8.465, 1.25, (1.92286, 18.9)),
        (15.0, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (4.584, 1.68, (1.58313, 59.38)),
        (-15.102, 0.1, None),
        (6.386, 1.2, (1.8061, 40.92)),
        (22.01, 0.5, (1.80518, 25.42)),
        (3.04, d10, None),  # 10
        (-13.0, 0.8, (1.52542, 55.78)),
        (-12.693, 0.1, None),
        (-23.585, 2.02, (1.52542, 55.78)),
        (-6.191, d14, None),
        (0.0, 0.5, (1.54771, 62.84)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.32, None),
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
