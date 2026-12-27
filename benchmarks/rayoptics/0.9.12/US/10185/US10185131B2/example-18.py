"""US10185131B2/example-18: zoom lens, 8 elements, 14.2 to 39.76 mm, f/3.9 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (14.2, 3.9, 42.82, 18.37, 13.13, 2.42),
    2: (23.76, 4.8, None, 8.34, 11.43, 10.69),
    3: (39.76, 6.5, None, 1.4, 11.0, 22.07),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.85248e-05, 3.71782e-07, 0.0),
    4: (0.0, -9.61224e-05, 4.44893e-07, 0.0),
    7: (0.0, -7.20814e-07, 1.26779e-06, 0.0),
    8: (0.0, 1.60731e-04, -1.32113e-06, 0.0),
    10: (0.0, -1.01583e-04, -6.78458e-06, 0.0),
    13: (0.0, -1.14019e-04, 4.12049e-06, -5.09907e-08),
    14: (0.0, -4.00338e-05, 1.82526e-06, -1.56473e-08),
    15: (0.0, 1.94949e-04, 0.0, 0.0),
    16: (0.0, 1.25752e-04, -1.39402e-06, 1.10294e-08),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.491, 0.95, (1.72903, 54.04)),  # 1
        (12.0, 7.2, None),
        (-28.891, 1.1, (1.55332, 71.68)),
        (221.973, 1.51, None),
        (34.919, 1.5, (1.94595, 17.98)),  # 5
        (53.053, d6, None),
        (9.583, 3.0, (1.497, 81.61)),
        (-26.491, 0.7, None),
        (0.0, 0.7, None),  # 9: stop
        (46.302, 3.0, (1.497, 81.54)),  # 10
        (-10.003, 0.8, (1.85049, 40.21)),
        (20.0, 1.99, None),
        (-30.59, 2.47, (1.77377, 47.17)),
        (-9.892, d14, None),
        (-11.344, 1.0, (1.497, 81.61)),  # 15
        (-50.473, d16, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
