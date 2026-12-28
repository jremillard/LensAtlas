"""US8854504B2/example-3: zoom lens, 10 elements, 18.54 to 53.93 mm, f/3.57 to 5.88. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d9, d13, d15, d19
    1: (18.54, 3.57, 36.38, 33.08, 4.24, 2.96, 8.28, 18.5),
    2: (34.69, 4.66, 21.49, 12.54, 4.4, 4.17, 7.08, 32.68),
    3: (53.93, 5.88, 14.21, 3.75, 6.33, 5.68, 5.57, 48.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.43107e-06, 7.37782e-08, 7.18334e-09, 0.0),
    17: (0.0, 4.44035e-05, 2.78931e-07, 1.27927e-08, -3.90848e-11),
}  # fmt: skip


def rows(d6, d9, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (63.836, 1.6, (1.83481, 42.7)),  # 1
        (19.975, 4.21, None),
        (76.003, 1.2, (1.65844, 50.9)),
        (19.85, 1.44, None),
        (20.861, 3.02, (2.00272, 19.3)),  # 5
        (31.417, d6, None),
        (45.751, 2.27, (1.51633, 64.1)),
        (-54.098, 0.7, (1.7552, 27.5)),
        (-58.643, d9, None),
        (11.418, 0.95, (1.84666, 23.8)),  # 10
        (8.78, 5.68, (1.48749, 70.2)),
        (1490.785, 1.0, None),
        (0.0, d13, None),  # 13: stop
        (-75.28, 1.8, (1.73077, 40.5)),
        (33.791, d15, None),  # 15
        (-8.925, 1.3, (1.58313, 59.4)),
        (-12.208, 0.5, None),
        (42.016, 3.08, (1.58144, 40.8)),
        (-57.056, d19, None),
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
