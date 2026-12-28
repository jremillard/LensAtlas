"""US8867143B2/example-4: zoom lens, 19 elements, 24.7 to 50.48 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d37
    1: (24.7, 4.12, 41.22, 1.21, 23.07, 37.48),
    2: (35.15, 4.12, 31.61, 15.76, 10.29, 45.52),
    3: (50.48, 4.12, 23.2, 30.36, 0.31, 56.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.81245e-06, -1.11498e-09, 1.14837e-12, 1.23775e-14),
}  # fmt: skip


def rows(d5, d13, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1618.788, 1.8, (1.85026, 32.3)),  # 1
        (53.723, 9.0, (1.7495, 35.3)),
        (336.311, 0.15, None),
        (62.893, 8.0, (1.51742, 52.4)),
        (8285.464, d5, None),  # 5
        (47.754, 1.3, (1.72903, 54)),
        (15.087, 11.35, None),
        (-40.19, 1.0, (1.6968, 55.5)),
        (42.175, 0.15, None),
        (31.019, 6.1, (1.71736, 29.5)),  # 10
        (-46.487, 1.5, None),
        (-27.605, 1.2, (1.80809, 22.8)),
        (-37.805, d13, None),
        (0.0, 1.5, None),
        (-181.794, 2.0, (1.43875, 94.9)),  # 15
        (-29.039, 0.48, None),
        (0.0, 0.5, None),  # 17: stop
        (-66.842, 1.35, (1.84666, 23.9)),
        (28.128, 0.84, None),
        (49.584, 3.0, (1.90366, 31.3)),  # 20
        (-52.34, 0.15, None),
        (25.212, 2.5, (1.497, 81.5)),
        (113.336, 2.24, None),
        (-33.255, 1.23, (1.64, 60.1)),
        (300.546, 2.13, None),  # 25
        (-65.277, 1.5, (1.59282, 68.6)),
        (44.277, 6.0, (1.6398, 34.5)),
        (-28.176, 7.79, None),
        (0.0, 6.06, None),
        (286.846, 3.6, (1.497, 81.5)),  # 30
        (-28.198, 0.07, None),
        (54.81, 5.81, (1.497, 81.5)),
        (-25.109, 1.14, (2.00069, 25.5)),
        (-72.291, 2.0, None),
        (112.921, 5.5, (1.7495, 35.3)),  # 35
        (-28.384, 1.5, (1.804, 46.6)),
        (31.949, d37, None),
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
