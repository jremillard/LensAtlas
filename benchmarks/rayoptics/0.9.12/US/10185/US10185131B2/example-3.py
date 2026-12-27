"""US10185131B2/example-3: zoom lens, 8 elements, 14.53 to 41.56 mm, f/3.67 to 5.74. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (14.53, 3.67, 41.19, 18.64, 4.97, 3.74),
    2: (24.63, 4.29, None, 6.09, 5.32, 9.25),
    3: (41.56, 5.74, None, 0.7, 2.51, 24.53),
}

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -5.01016e-05, -6.21902e-08),
    8: (0.225, 8.77419e-05, 7.86763e-08),
    15: (0.0, -1.34322e-05, 2.52661e-07),
    16: (0.0, 2.4654e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.995, 0.9, (1.83481, 42.71)),  # 1
        (12.696, 4.1, None),
        (-42.06, 0.8, (1.72916, 54.68)),
        (-95.241, 0.3, None),
        (20.768, 2.18, (1.84666, 23.78)),  # 5
        (47.496, d6, None),
        (10.82, 3.46, (1.7432, 49.34)),
        (-57.21, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (-139.774, 0.8, (1.90366, 31.32)),  # 10
        (7.933, 3.72, (1.497, 81.61)),
        (-13.585, d12, None),
        (-18.82, 2.34, (1.63493, 23.9)),
        (-10.81, 2.5, None),
        (-8.315, 1.0, (1.53071, 55.69)),  # 15
        (-147.917, d16, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 2.1, None),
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
