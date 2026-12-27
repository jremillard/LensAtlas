"""US9523843B2/table-1: zoom lens, 20 elements, 18.561 to 291.574 mm, f/3.6 to 5.87. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d28, d35
    1: (18.5608, 3.60018, 38.95554, 2.1467, 34.3383, 3.3875, 9.4494, 39.152419),
    2: (104.15546, 5.60084, None, 55.8603, 11.4625, 10.6693, 2.1676, 70.612799),
    3: (291.57422, 5.87404, None, 80.5369, 2.0, 11.8369, 1.0, 82.776427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.0, 3.6188e-06, -6.1068e-09, -4.6738e-12, 5.7766e-14),
    24: (1.0, 3.8194e-06, -1.7245e-09, 0.0, 0.0),
    29: (1.0, -1.6363e-05, 8.9438e-09, -2.9815e-11, 2.8763e-14),
}  # fmt: skip


def rows(d5, d15, d23, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (205.0918, 2.0, (1.882997, 40.76)),  # 1
        (67.5242, 9.0719, (1.456, 91.2)),
        (-361.4271, 0.1, None),
        (70.1004, 6.867, (1.603001, 65.46)),
        (-2470.8379, d5, None),  # 5
        (84.7687, 0.15, (1.55389, 38.09)),
        (73.9375, 1.2, (1.834807, 42.72)),
        (17.0367, 6.4697, None),
        (-49.4822, 1.0, (1.816, 46.62)),
        (52.1406, 0.15, None),  # 10
        (31.6149, 5.4508, (1.76182, 26.56)),
        (-44.4482, 1.1935, None),
        (-25.1358, 1.0, (1.816, 46.62)),
        (64.5036, 2.4219, (1.80809, 22.79)),
        (-166.5431, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (63.1022, 3.4913, (1.59319, 67.87)),
        (-50.2215, 0.1, None),
        (58.6826, 2.722, (1.48749, 70.41)),
        (-121.4345, 0.1, None),  # 20
        (48.6432, 4.1042, (1.48749, 70.41)),
        (-34.5008, 1.0, (1.80809, 22.79)),
        (-205.1599, d23, None),
        (-66.9686, 1.0, (1.693501, 53.2)),
        (26.5712, 2.1581, (1.76182, 26.56)),  # 25
        (63.3384, 4.7873, None),
        (-24.7041, 1.0, (1.729157, 54.66)),
        (-74.8636, d28, None),
        (-569.7942, 3.9609, (1.58913, 61.16)),
        (-23.535, 0.1, None),  # 30
        (37.1485, 5.006, (1.48749, 70.41)),
        (-45.1969, 1.7164, None),
        (-107.0363, 1.0, (1.882997, 40.76)),
        (23.3621, 4.5016, (1.548141, 45.79)),
        (-637.5585, d35, None),  # 35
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
