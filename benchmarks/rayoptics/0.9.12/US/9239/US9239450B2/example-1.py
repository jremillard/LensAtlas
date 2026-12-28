"""US9239450B2/example-1: zoom lens, 13 elements, 3.81 to 36.88 mm, f/1.85 to 2.88. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d26
    1: (3.81, 1.85, 34.67, 0.89, 22.96, 5.45, 5.19),
    2: (5.91, 2.16, 22.93, 7.24, 16.6, 3.91, 6.72),
    3: (36.88, 2.88, 4.7, 22.08, 1.76, 3.5, 7.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (-0.917104, 4.1971e-06, 1.71587e-07, -1.29887e-09),
    22: (-1.08261, -7.66519e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-63.208, 1.5, (1.84666, 23.9)),  # 1
        (51.331, 1.73, None),
        (1468.263, 3.18, (1.60311, 60.6)),
        (-55.161, 0.16, None),
        (43.32, 4.51, (1.804, 46.6)),  # 5
        (-87.75, 0.14, None),
        (27.022, 2.64, (1.7725, 49.6)),
        (60.837, d8, None),
        (105.593, 0.8, (1.83481, 42.7)),
        (6.455, 2.77, None),  # 10
        (-36.862, 0.7, (1.83481, 42.7)),
        (71.649, 0.8, None),
        (-19.965, 0.6, (1.804, 46.6)),
        (41.334, 0.47, None),
        (21.352, 1.79, (1.92286, 18.9)),  # 15
        (-42.672, d16, None),
        (0.0, 2.44, None),  # 17: stop
        (10.555, 2.81, (1.58313, 59.4)),
        (-80.035, 5.19, None),
        (-85.967, 0.7, (1.76182, 26.5)),  # 20
        (12.102, 0.26, None),
        (16.137, 2.33, (1.58313, 59.4)),
        (-23.033, d23, None),
        (11.593, 2.98, (1.60311, 60.6)),
        (-18.419, 0.7, (1.92286, 18.9)),  # 25
        (-61.971, d26, None),
        (0.0, 2.16, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
