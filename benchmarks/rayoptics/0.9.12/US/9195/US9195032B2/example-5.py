"""US9195032B2/example-5: zoom lens, 9 elements, 4.66 to 17.84 mm, f/2.04 to 4.74. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.66, 2.04, 41.63, 18.05, 3.25, 2.6, 1.82),
    2: (9.03, 3.2, None, 9.83, 1.49, 13.34, 1.05),
    3: (17.84, 4.74, None, 1.1, 4.31, 19.81, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.04381e-05, 1.69477e-07, -3.87833e-09, -1.36632e-11),
    2: (-0.492, -2.91981e-04, 7.67946e-08, -3.49219e-08, 0.0),
    8: (-0.344, -9.23458e-05, 1.87782e-07, 0.0, 0.0),
    9: (0.0, 2.09424e-04, -1.23347e-06, 1.33931e-08, 0.0),
    17: (0.0, -7.90656e-05, 2.39362e-06, -2.08011e-07, 0.0),
    19: (0.0, 1.40524e-03, -3.31802e-05, 3.67016e-07, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-34.51, 0.7, (1.7432, 49.34)),  # 1
        (7.237, 2.39, None),
        (0.0, 9.8, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (24.395, 1.42, (1.92286, 18.9)),  # 5
        (53.426, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (9.381, 2.31, (1.58313, 59.38)),
        (-21.518, 0.2, None),
        (8.407, 2.12, (1.51633, 64.14)),  # 10
        (14.279, 0.5, (1.84666, 23.78)),
        (6.264, 1.25, None),
        (467.915, 0.5, (1.58313, 59.38)),
        (7.691, 2.0, (1.497, 81.54)),
        (-12.607, d15, None),  # 15
        (21.992, 0.7, (1.51633, 64.14)),
        (7.383, d17, None),
        (21.746, 3.02, (1.58313, 59.38)),
        (-10.431, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
