"""US10761305B2/data-1: zoom lens, 12 elements, 9.06 to 42.68 mm, f/2.06 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d16, d18, d21, d23
    1: (9.06, 2.06, 35.52, 0.3, 11.11, 5.69, 2.62, 1.47, 3.17, 6.06),
    2: (20.45, 3.09, 20.52, 8.09, 2.47, 3.44, 2.84, 3.63, 1.82, 12.67),
    3: (42.68, 4.12, 10.47, 16.91, 0.7, 1.2, 1.2, 8.84, 8.26, 10.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.31742e-05, -4.55564e-07, -4.19545e-09, 9.51074e-11),
    11: (0.0, -5.73243e-05, 2.32783e-07, 0.0, 0.0),
    12: (0.0, 1.51306e-05, 3.0592e-07, 1.25557e-09, -1.61164e-11),
    21: (0.0, 4.29039e-05, -4.64752e-07, 2.32581e-08, -4.09714e-10),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.748, 0.8, (1.94595, 18)),  # 1
        (25.706, 3.3, (1.8042, 46.5)),
        (543.18, d3, None),
        (80.064, 0.7, (1.77444, 49.2)),
        (9.248, 5.71, None),  # 5
        (-15.545, 0.4, (1.72897, 54.1)),
        (110.339, 0.1, None),
        (41.819, 1.06, (1.95906, 17.5)),
        (-138.749, d9, None),
        (0.0, d10, None),  # 10: stop
        (13.691, 3.03, (1.72933, 54)),
        (-42.93, 0.1, None),
        (9.121, 2.43, (1.815, 43.9)),
        (34.741, 0.4, (1.85478, 24.8)),
        (6.849, 2.59, None),  # 15
        (0.0, d16, None),
        (30.04, 1.66, (1.497, 81.5)),
        (-35.458, d18, None),
        (-16.381, 1.77, (1.48749, 70.2)),
        (-8.842, 0.4, (1.83481, 42.7)),  # 20
        (-26.61, d21, None),
        (22.374, 3.14, (1.58137, 52.5)),
        (-52.492, d23, None),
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
