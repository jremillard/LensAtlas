"""US7830612B2/example-6: zoom lens, 11 elements, 5.15 to 50.36 mm, f/3.4 to 5.77. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (5.15, 3.4, 36.8, 0.68, 12.68, 1.22, 3.09, 5.0),
    2: (15.41, 4.58, 14.03, 12.96, 4.95, 2.54, 7.73, 4.05),
    3: (50.36, 5.77, 4.37, 24.6, 1.01, 2.1, 13.52, 3.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-2.39987, -1.26814e-04, 2.25922e-05, -1.4725e-06, -1.37571e-10),
    13: (-5.1062, 7.59035e-05, 2.25827e-05, -9.87818e-07, -3.53221e-11),
    20: (0.267619, 8.01417e-05, -8.57578e-06, -9.35838e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.487, 1.15, (1.84666, 23.9)),  # 1
        (27.522, 3.65, (1.48749, 70.2)),
        (-182.544, 0.2, None),
        (32.533, 2.03, (1.713, 53.9)),
        (116.441, d5, None),  # 5
        (253.91, 1.0, (1.883, 40.8)),
        (5.823, 2.5, None),
        (-21.927, 0.8, (1.7725, 49.6)),
        (19.018, 0.22, None),
        (10.866, 1.53, (1.92286, 18.9)),  # 10
        (62.902, d11, None),
        (13.143, 1.91, (1.58313, 59.4)),
        (-12.88, 1.58, None),
        (0.0, 1.97, None),  # 14: stop
        (66.373, 0.9, (1.92286, 18.9)),  # 15
        (9.666, 0.1, None),
        (11.022, 1.67, (1.7725, 49.6)),
        (-10.269, d18, None),
        (26.314, 0.8, (1.6935, 53.2)),
        (5.731, d20, None),  # 20
        (-157.045, 1.8, (1.83481, 42.7)),
        (-12.096, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.36, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
