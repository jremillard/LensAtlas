"""US9880376B2/embodiment-1: zoom lens, 14 elements, 9.17 to 88.38 mm, f/2.88 to 5.77. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d12, d23, d25
    1: (9.17, 2.88, 41.5, 0.65, 20.0, 4.57, 3.43),
    2: (35.39, 4.95, None, 18.71, 5.24, 11.69, 13.41),
    3: (88.38, 5.77, None, 33.11, 0.32, 11.79, 19.73),
}

ASPHERES = {  # surface: K, A4
    13: (-0.38087, -1.93618e-05),
    14: (3798.65, 7.61748e-06),
    20: (-4.6398, 3.70395e-05),
}  # fmt: skip


def rows(d5, d12, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.515, 1.4, (1.90366, 31.3)),  # 1
        (33.62, 4.81, (1.59522, 67.7)),
        (213.334, 0.17, None),
        (39.55, 3.95, (1.59522, 67.7)),
        (344.053, d5, None),  # 5
        (428.645, 0.8, (1.883, 40.8)),
        (9.873, 4.7, None),
        (-27.499, 0.7, (1.62299, 58.2)),
        (37.697, 0.39, None),
        (19.346, 2.11, (1.95906, 17.5)),  # 10
        (91.549, 0.65, (1.83481, 42.7)),
        (42.465, d12, None),
        (9.58, 2.37, (1.6935, 53.2)),
        (493.816, 1.49, None),
        (27.07, 0.7, (1.85478, 24.8)),  # 15
        (8.227, 0.55, None),
        (14.036, 1.17, (1.91082, 35.3)),
        (31.141, 2.86, None),
        (0.0, 5.99, None),  # 19: stop
        (21.347, 2.7, (1.58313, 59.4)),  # 20
        (-13.971, 0.2, None),
        (-14.044, 0.6, (1.69895, 30.1)),
        (-43.495, d23, None),
        (-27.858, 0.6, (1.497, 81.5)),
        (67.925, d25, None),  # 25
        (15.819, 3.66, (1.497, 81.5)),
        (112.668, 3.09, None),
        (0.0, 2.39, (1.51633, 64.1)),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
