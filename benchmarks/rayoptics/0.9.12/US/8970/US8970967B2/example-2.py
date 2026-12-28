"""US8970967B2/example-2: zoom lens, 17 elements, 24.7 to 68 mm, f/3.43 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d13, d20, d25, d29
    1: (24.7, 3.43, 41.22, 56.93, 4.22, 16.9, -0.05, 4.01),
    2: (37.34, 3.66, 30.09, 28.76, 8.36, 12.16, 3.11, 11.06),
    3: (68.0, 4.12, 17.65, 4.16, 20.23, -0.3, 9.92, 14.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.30907e-06, 4.09149e-10, -1.26586e-12, 1.24314e-15, -4.49322e-19),
    31: (0.0, -3.19475e-07, -9.95606e-09, 5.99583e-11, -1.90767e-13, 2.31903e-16),
}  # fmt: skip


def rows(d6, d13, d20, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (184.61, 2.5, (1.7725, 49.6)),  # 1
        (33.433, 12.73, None),
        (-167.246, 2.3, (1.7725, 49.6)),
        (105.61, 0.18, (1.61937, 19.2)),
        (62.389, 4.59, (1.92286, 18.9)),  # 5
        (178.037, d6, None),
        (904.178, 1.9, (1.80518, 25.4)),
        (51.491, 6.48, (1.7725, 49.6)),
        (-132.108, 0.15, None),
        (89.842, 3.92, (1.83481, 42.7)),  # 10
        (-723.693, 0.15, None),
        (43.869, 5.25, (1.6968, 55.5)),
        (484.593, d13, None),
        (0.0, 2.21, None),  # 14: stop
        (-122.925, 1.3, (1.883, 40.8)),  # 15
        (44.454, 2.19, None),
        (-109.062, 1.3, (1.71999, 50.2)),
        (38.624, 2.48, (1.80518, 25.4)),
        (-106.734, 0.69, None),
        (0.0, d20, None),  # 20
        (121.354, 1.3, (1.84666, 23.9)),
        (26.451, 4.23, (1.497, 81.5)),
        (-63.654, 0.15, None),
        (34.07, 4.19, (1.6516, 58.5)),
        (-150.671, d25, None),  # 25
        (302.906, 2.65, (1.84666, 23.9)),
        (-47.343, 0.21, None),
        (-50.272, 1.2, (1.834, 37.2)),
        (26.891, d29, None),
        (62.832, 4.68, (1.58313, 59.4)),  # 30
        (-100.352, 40.33, None),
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
