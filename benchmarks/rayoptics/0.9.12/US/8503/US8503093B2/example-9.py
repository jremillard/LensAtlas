"""US8503093B2/example-9: zoom lens, 6 elements, 3.63 to 16.35 mm, f/2.72 to 6.95. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (3.63, 2.72, 43.33, 10.422, 2.948, 1.519, 0.400847),
    2: (7.7, 4.07, None, 3.57, 6.712, 1.635, 0.405221),
    3: (16.35, 6.95, None, 0.334, 14.999, 1.892, 0.422433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (5.352, -7.9897e-04, -6.0381e-05, 3.8609e-06, 1.2414e-07),
    4: (0.0, -1.1791e-03, -2.3964e-05, 2.9507e-06, 6.63e-08),
    5: (-0.165, -1.178e-03, 0.0, 0.0, 0.0),
    6: (0.0, 6.4163e-04, 0.0, 0.0, 0.0),
    12: (0.0, 1.3503e-03, -7.8321e-05, 2.4062e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-102.4852, 0.7, (1.755, 52.3)),  # 1
        (4.4036, 1.25, None),
        (10.3541, 1.65, (1.632, 23.4)),
        (75.6572, d4, None),
        (4.5335, 1.4, (1.59201, 67.1)),  # 5
        (-11.0929, 0.0, None),
        (0.0, 0.1, None),  # 7: stop
        (3.8877, 1.25, (1.7725, 49.6)),
        (-23.255, 0.4, (1.85026, 32.4)),
        (2.3444, d10, None),  # 10
        (83.7966, 1.75, (1.5311, 56)),
        (-7.4763, d12, None),
        (0.0, 0.71, (1.5168, 64.1)),
        (0.0, d14, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
