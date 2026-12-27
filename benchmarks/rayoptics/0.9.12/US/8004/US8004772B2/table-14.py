"""US8004772B2/table-14: zoom lens, 8 elements, 5.542 to 26.502 mm, f/2.89 to 6.1. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (5.5419, 2.88513, 43.7864, 16.7018, 2.9482, 4.6153, 0.508387),
    2: (12.5134, 4.73316, None, 5.2335, 11.5357, 3.9206, 0.464364),
    3: (26.5024, 6.09875, None, 0.2434, 26.7513, 3.0982, 0.505788),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.86219e-06, 5.09247e-07, -5.94077e-09, 1.6457e-12, 0.0, 0.0),
    2: (-1.53666, 5.02282e-04, 4.46163e-06, -9.10715e-07, 4.91821e-08, -1.09034e-09, 8.46522e-12),
    3: (0.0, 5.74073e-05, 3.98544e-06, -6.026e-07, 2.93515e-08, -6.16876e-10, 4.72214e-12),
    5: (0.0, -3.87012e-04, 1.94856e-06, -3.17953e-06, 4.47726e-07, -3.24123e-08, 9.30481e-10),
    14: (0.0, 2.21186e-04, -1.82685e-05, 5.87291e-07, 7.67561e-09, -4.19983e-10, 0.0),
    15: (0.0, 3.95412e-04, -2.36935e-05, 8.28888e-07, 3.84189e-09, -4.16995e-10, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (177.478, 1.039, (1.85976, 40.6)),  # 1
        (6.636, 2.057, None),
        (11.131, 2.324, (1.99537, 20.7)),
        (21.129, d4, None),
        (6.034, 1.851, (1.80434, 40.8)),  # 5
        (143.527, 0.201, None),
        (15.895, 1.28, (1.72916, 54.7)),
        (-20.091, 0.012, (1.56732, 42.8)),
        (-20.091, 0.479, (1.76182, 26.6)),
        (4.562, 0.746, None),  # 10
        (24.993, 1.113, (1.6968, 55.5)),
        (-26.97, 0.487, None),
        (0.0, d13, None),  # 13: stop
        (-141.285, 1.538, (1.68863, 52.8)),
        (-14.748, d15, None),  # 15
        (0.0, 0.341, (1.5168, 64.2)),
        (0.0, 0.609, None),
        (0.0, 0.609, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
