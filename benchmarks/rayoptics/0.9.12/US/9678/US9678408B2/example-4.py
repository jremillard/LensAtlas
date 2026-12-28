"""US9678408B2/example-4: zoom lens, 12 elements, 15.62 to 42.97 mm, f/2.5 to 2.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d7, d12, d15, d18, d20, d22
    1: (15.62, 2.5, 35.65, 24.56, 0.09, 1.52, 0.28, 1.95, 3.18, 13.14),
    2: (29.46, 2.88, 24.22, 2.6, 4.8, 1.28, 2.49, 4.51, 5.32, 17.03),
    3: (42.97, 2.88, 17.63, 0.95, 0.09, 0.39, 7.44, 6.32, 2.97, 20.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -9.74919e-06, -6.24164e-09, 2.0832e-10, -3.58322e-13),
    3: (0.0, 2.63433e-06, -5.70372e-08, 3.17559e-10, -2.4669e-12),
    8: (0.0, -6.73244e-07, 5.48987e-09, -1.15789e-10, 2.43864e-13),
    18: (0.0, 6.56717e-05, -1.90965e-07, -5.11771e-11, 0.0),
}  # fmt: skip


def rows(d6, d7, d12, d15, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.757, 1.73, (1.72593, 54)),  # 1
        (16.634, 4.36, None),
        (-845.569, 0.99, (1.85135, 40.1)),
        (41.806, 0.39, None),
        (38.97, 1.48, (1.94595, 18)),  # 5
        (91.513, d6, None),
        (0.0, d7, None),  # 7: stop
        (22.484, 2.42, (1.83635, 40.4)),
        (70.946, 1.28, None),
        (28.848, 3.39, (1.83556, 42.7)),  # 10
        (-69.857, 1.4, (1.85478, 24.8)),
        (53.498, d12, None),
        (20.045, 0.69, (1.83862, 35.3)),
        (9.968, 7.17, (1.61385, 60.6)),
        (-50.851, d15, None),  # 15
        (-44.516, 2.49, (1.728, 28.5)),
        (-8.679, 0.59, (1.79389, 30.4)),
        (25.617, d18, None),
        (41.856, 3.72, (1.83662, 42.9)),
        (-31.671, d20, None),  # 20
        (-49.442, 0.68, (1.497, 81.5)),
        (44.324, d22, None),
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
