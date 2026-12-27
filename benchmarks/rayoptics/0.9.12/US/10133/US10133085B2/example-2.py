"""US10133085B2/example-2: zoom lens, 20 elements, 12.371 to 98.421 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d35
    1: (12.371, 4.08, 41.5, 0.6, 30.615, 1.732, 2.573, 14.676022),
    2: (34.618, 4.082, None, 24.757, 9.961, 11.18, 5.919, 14.677688),
    3: (98.421, 4.077, None, 54.714, 1.43, 20.258, 10.376, 14.683348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.2988e-05, 1.2693e-07, -1.0541e-09, 2.7053e-12),
    7: (0.0, 1.9823e-06, 1.4018e-07, 2.0016e-09, -2.1018e-11),
    14: (0.0, 2.6492e-05, 1.205e-07, 1.0185e-09, -4.2548e-13),
    15: (0.0, 8.7485e-05, 1.8179e-07, 8.6259e-10, 0.0),
    21: (0.0, -6.5574e-06, 2.1171e-08, 2.1192e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.604, 2.25, (1.85478, 24.8)),  # 1
        (62.092, 8.144, (1.497, 81.54)),
        (701.981, 0.15, None),
        (55.484, 5.211, (1.497, 81.54)),
        (113.234, d5, None),  # 5
        (135.727, 1.5, (1.88202, 37.22)),
        (14.056, 6.845, None),
        (-22.42, 1.0, (1.6968, 55.53)),
        (19.21, 5.822, (2.001, 29.13)),
        (-27.768, 0.729, None),  # 10
        (-19.052, 1.0, (1.883, 40.76)),
        (-136.592, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (27.524, 2.702, (1.58313, 59.38)),
        (-157.735, 2.481, None),  # 15
        (1402.695, 3.837, (1.497, 81.54)),
        (-23.561, 0.2, None),
        (728.744, 1.0, (1.74077, 27.79)),
        (23.023, 6.953, (1.497, 81.54)),
        (-22.28, d20, None),  # 20
        (238.879, 0.9, (1.8061, 40.92)),
        (12.341, 2.157, (1.8081, 22.76)),
        (21.212, d23, None),
        (39.813, 3.913, (1.497, 81.54)),
        (-34.521, 1.293, None),  # 25
        (-100.711, 2.029, (1.8081, 22.76)),
        (-33.629, 0.9, (1.59282, 68.62)),
        (35.675, 1.833, None),
        (-121.577, 0.9, (1.7725, 49.6)),
        (36.543, 1.417, None),  # 30
        (30.913, 4.964, (1.497, 81.54)),
        (-48.312, 0.2, None),
        (37.497, 1.3, (1.92119, 23.96)),
        (19.614, 6.886, (1.48749, 70.23)),
        (-53.176, d35, None),  # 35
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
