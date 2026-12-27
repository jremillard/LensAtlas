"""US12625353B2/example-7: zoom lens, 11 elements, 20.6 to 48.5 mm, f/4.1 to 5.88. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (20.6, 4.1, 46.39, 26.05, 1.0, 2.72),
    2: (31.11, 5.2, None, 13.88, 2.05, 13.84),
    3: (48.5, 5.88, None, 1.7, 6.67, 21.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -2.18376e-04, 8.06571e-07, -7.88304e-09),
    19: (0.0, -1.88281e-04, 7.884e-07, -4.74781e-09),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.299, 1.5, (1.755, 52.3)),  # 1
        (18.914, 8.16, None),
        (-142.144, 1.2, (1.59282, 68.6)),
        (30.217, 5.54, None),
        (33.034, 2.03, (1.963, 24.1)),  # 5
        (50.217, d6, None),
        (3588.151, 3.04, (1.53775, 74.7)),
        (-40.853, 1.62, None),
        (23.007, 4.07, (1.79952, 42.2)),
        (-26.519, 1.01, (1.95375, 32.3)),  # 10
        (79.436, 3.46, None),
        (0.0, 5.69, None),  # 12: stop
        (28.102, 1.0, (1.8515, 40.8)),
        (11.348, 4.25, (1.59522, 67.7)),
        (-45.381, d15, None),  # 15
        (41.052, 0.8, (1.51742, 52.4)),
        (15.294, 6.27, None),
        (-51.838, 2.1, (1.5311, 55.9)),
        (-1006.304, d19, None),
        (-200.0, 5.59, (1.7725, 49.6)),  # 20
        (-45.565, 19.41, None),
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
