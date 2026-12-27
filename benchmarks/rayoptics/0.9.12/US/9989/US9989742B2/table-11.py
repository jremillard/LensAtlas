"""US9989742B2/table-11: zoom lens, 12 elements, 7.2 to 13.6 mm, f/3.55 to 4.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d2, d9, d11, d21, d23
    1: (7.2, 3.55, 48.495, 2.003, 16.478, 5.416, 8.177, 2.178177),
    2: (9.2, 3.93, None, 6.774, 9.353, 5.079, 10.868, 2.178191),
    3: (13.6, 4.76, None, 9.923, 1.6, 4.001, 16.551, 2.177599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.1413, 2.71136e-04, -1.43827e-06, 1.29997e-08, -7.11747e-11),
    6: (-4.2267, 2.90451e-04, -1.49834e-06, 1.79993e-08, -6.44088e-11),
    21: (0.7548, 1.63105e-04, 9.568e-07, 5.9125e-09, 3.58088e-11),
}  # fmt: skip


def rows(d2, d9, d11, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.4129, 6.5983, (1.5168, 63.88)),  # 1
        (32.2463, d2, None),
        (21.3416, 1.6, (1.69412, 53.35)),
        (9.1366, 8.51, None),
        (-101.6596, 1.0, (1.77387, 47.25)),  # 5
        (13.7116, 4.1, None),
        (42.4699, 1.0, (1.49782, 82.57)),
        (14.6837, 3.55, (1.834, 37.18)),
        (108.9141, d9, None),
        (72.2919, 1.35, (1.58144, 40.98)),  # 10
        (-43.039, d11, None),
        (0.0, 0.8, None),  # 12: stop
        (14.4857, 2.0, (1.49782, 82.57)),
        (-14.0908, 0.8, (1.744, 44.8)),
        (33.6293, 1.33, None),  # 15
        (12.9152, 0.8, (1.85026, 32.35)),
        (10.0596, 3.15, (1.5168, 63.88)),
        (-23.5021, 4.44, None),
        (78.982, 4.0, (1.49782, 82.57)),
        (-8.9039, 1.0, (1.77387, 47.25)),  # 20
        (-50.0522, d21, None),
        (0.0, 2.79, (1.5168, 64.11)),
        (0.0, d23, None),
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
