"""US8988782B2/example-7: zoom lens, 8 elements, 3.31 to 18.83 mm, f/2.88 to 6.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.31, 2.88, 44.9, 16.71, 0.37, 1.57, 4.23),
    2: (10.89, 4.48, 19.59, 2.52, 7.63, 3.68, 4.44),
    3: (18.83, 6.08, 11.63, 0.59, 9.41, 12.58, 3.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (27044.9, -1.29136e-04, 3.58661e-06, -5.50118e-08, 2.35504e-10),
    2: (-1.73888, 9.66331e-04, -1.23088e-05, 3.04529e-07, -6.98689e-09),
    6: (-0.307844, -2.47442e-04, -1.5666e-05, 2.11722e-06, -2.44666e-07),
    7: (23826.0, 4.60256e-04, -8.77407e-06, 1.21923e-06, -2.78154e-07),
    12: (0.153751, -1.0595e-04, -3.53891e-05, 1.9372e-06, -1.32949e-07),
    17: (12.4583, 3.85588e-04, -1.35466e-05, 6.68126e-07, -9.48034e-09),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1410.574, 0.7, (1.85135, 40.1)),  # 1
        (4.55, 2.47, None),
        (10.222, 1.4, (2.14352, 17.8)),
        (18.28, d4, None),
        (0.0, -0.3, None),  # 5
        (6.747, 1.82, (1.83441, 37.3)),
        (-742.861, 0.2, None),
        (7.177, 0.89, (1.497, 81.5)),
        (24.357, 0.4, (1.92286, 20.9)),
        (4.941, 1.02, None),  # 10
        (-27.497, 1.04, (1.55332, 71.7)),
        (-5.89, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (25.48, 0.7, (1.48749, 70.2)),
        (11.353, d15, None),  # 15
        (19.674, 1.58, (1.58313, 59.4)),
        (-24.556, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.3, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
