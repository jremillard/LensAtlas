"""US10185131B2/example-13: zoom lens, 6 elements, 14.5 to 36.25 mm, f/3.9 to 6.2. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.5, 3.9, 41.905, 19.34, 12.97, 2.0),
    2: (23.03, 4.8, None, 7.5, 11.64, 8.72),
    3: (36.25, 6.2, None, 0.78, 9.2, 20.73),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.16538e-06, 0.0, 0.0),
    2: (0.0, -1.23207e-05, 1.18638e-07, -1.2e-09),
    5: (0.0, -5.96405e-05, -3.71724e-07, 0.0),
    6: (0.0, -4.0713e-06, -1.06665e-07, -3.99991e-09),
    10: (0.0, -1.86001e-05, 0.0, 0.0),
    11: (-50.0, -4.34806e-04, -4.8673e-07, 7.5967e-09),
    12: (0.0, -3.5147e-04, 1.30497e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (611.551, 1.0, (1.76802, 49.24)),  # 1
        (13.1, 6.59, None),
        (17.0, 2.0, (2.00069, 25.46)),
        (23.343, d4, None),
        (15.056, 5.08, (1.55332, 71.68)),  # 5
        (219.586, 0.92, None),
        (0.0, 0.7, None),  # 7: stop
        (24.013, 0.8, (1.90366, 31.32)),
        (10.356, 4.96, (1.59201, 67.02)),
        (-32.348, d10, None),  # 10
        (139.17, 3.07, (1.61881, 63.85)),
        (19.706, d12, None),
        (0.0, 3.5, (1.51633, 64.14)),
        (0.0, 2.0, None),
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
