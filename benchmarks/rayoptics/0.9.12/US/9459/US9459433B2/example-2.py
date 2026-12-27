"""US9459433B2/example-2: zoom lens, 17 elements, 40.81 to 147 mm, f/2.87 to 2.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d23, d25
    1: (40.81, 2.87, 15.19, 2.0, 59.2666, 2.5, 14.8029, 2.99285),
    2: (77.27, 2.88, None, 32.85155, 28.41505, 4.17182, 12.98376, 3.14018),
    3: (147.0, 2.88, None, 59.48055, 1.78605, 3.17256, 14.13682, 2.9864),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -1.2015e-06, 1.3512e-08, 5.8359e-12),
    15: (0.0, 2.0862e-05, 2.9914e-09, 1.7848e-11),
    19: (0.0, 7.8102e-06, -3.7124e-08, -2.8476e-11),
    20: (0.0, 4.2836e-06, -3.2041e-08, -1.2079e-11),
    23: (-0.7549, 6.2561e-06, 5.7318e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d23, d25):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (153.9342, 2.6, (1.7552, 27.51)),  # 1
        (89.4468, 8.14, (1.53775, 74.69)),
        (-452.3801, 0.15, None),
        (105.1859, 5.38, (1.43875, 94.93)),
        (537.9832, d5, None),  # 5
        (-4251.3406, 3.43, (1.84666, 23.78)),
        (-100.3661, 0.15, None),
        (-241.8921, 1.6, (1.48749, 70.23)),
        (31.6758, 2.74, (1.84666, 23.78)),
        (37.29, 5.72, None),  # 10
        (-43.0873, 1.5, (1.83481, 42.71)),
        (1933.9919, d12, None),
        (0.0, 1.5, None),  # 13: stop
        (30.8214, 6.05, (1.497, 81.54)),
        (-84.2156, 4.98, None),  # 15
        (74.7979, 1.5, (1.8, 29.84)),
        (26.8987, 6.79, (1.53775, 74.69)),
        (-48.7068, 0.15, None),
        (1439.8277, 2.96, (1.58313, 59.38)),
        (-57.567, d20, None),  # 20
        (388.4895, 1.72, (1.92286, 18.9)),
        (-105.4464, 1.1, (1.7432, 49.29)),
        (20.6986, d23, None),
        (-65.14, 1.2, (1.61293, 37)),
        (30.391, d25, None),  # 25
        (39.2635, 3.25, (1.83481, 42.71)),
        (-368.4753, 0.15, None),
        (59.0291, 1.6, (1.78472, 25.68)),
        (42.3668, 2.76, (1.83481, 42.71)),
        (300.0, 24.7617, None),  # 30
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
