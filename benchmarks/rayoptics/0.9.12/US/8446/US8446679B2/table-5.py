"""US8446679B2/table-5: zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 16.07, 5.746, 2.178, 4.002218),
    2: (28.01, 4.8, 28.3, 9.971, 3.401, 11.96, 4.003028),
    3: (53.0, 6.7, 15.1, 2.0, 1.394, 33.728, 4.009106),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.929e-04, -9.473e-07, 0.0),
    10: (0.0, 1.392e-05, -3.276e-07, 0.0),
    11: (0.0, 2.739e-05, 1.642e-07, 0.0),
    13: (0.0, 4.397e-05, 1.392e-06, 6.448e-09),
    14: (0.0, -2.479e-05, 7.396e-07, 1.127e-08),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-617.73, 1.2, (1.618, 63.4)),  # 1
        (13.287, 3.3, None),
        (16.041, 2.2, (1.84666, 23.8)),
        (23.384, d4, None),
        (0.0, 1.0, None),  # 5: stop
        (13.168, 4.6, (1.497, 81.6)),
        (-13.157, 1.1, (1.90366, 31.3)),
        (-42.053, 1.771, None),
        (-113.546, 4.46, (1.59201, 67)),
        (-12.046, d10, None),  # 10
        (176.416, 1.5, (1.52538, 56.3)),
        (20.741, 1.61, None),
        (-79.945, 2.36, (1.60641, 27.2)),
        (-29.955, 3.83, None),
        (-8.993, 1.2, (1.58913, 61.2)),  # 15
        (-21.985, d16, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d18, None),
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
