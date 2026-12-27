"""US10185131B2/example-7: zoom lens, 9 elements, 14.28 to 41.23 mm, f/3.62 to 6.05. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (14.28, 3.62, 41.68, 15.85, 5.08, 2.18),
    2: (24.26, 4.75, None, 6.4, 3.86, 9.88),
    3: (41.23, 6.05, None, 0.7, 2.75, 22.56),
}

ASPHERES = {  # surface: K, A4, A6
    7: (-2.544, 1.76956e-04, -3.66344e-07),
    8: (0.0, 1.25692e-04, 0.0),
    14: (0.0, 1.00086e-04, 1.40362e-07),
    15: (0.0, -1.72491e-05, -1.12951e-06),
    18: (0.0, -1.14712e-04, 1.20103e-07),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.0, 0.9, (1.83481, 42.71)),  # 1
        (12.636, 4.54, None),
        (-29.146, 0.8, (1.91082, 35.25)),
        (-64.993, 0.3, None),
        (23.143, 1.93, (1.92286, 18.9)),  # 5
        (45.612, d6, None),
        (10.8, 3.31, (1.58313, 59.38)),
        (-35.588, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (14.449, 1.59, (1.55332, 71.68)),  # 10
        (-34.089, 1.01, (1.90366, 31.32)),
        (11.691, 1.5, None),
        (-30.368, 1.44, (1.58313, 59.38)),
        (-9.367, d14, None),
        (-18.814, 2.0, (1.63493, 23.9)),  # 15
        (-12.0, 2.5, None),
        (-9.0, 1.0, (1.53071, 55.69)),
        (-542.769, d18, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 2.1, None),  # 20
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
