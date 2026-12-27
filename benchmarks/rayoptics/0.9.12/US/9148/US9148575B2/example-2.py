"""US9148575B2/example-2: zoom lens, 8 elements, 2.22 to 9.99 mm, f/1.43 to 2.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (2.22, 1.43, 41.6, 14.0, 1.5, 1.43, 0.486727),
    2: (4.99, 1.92, None, 4.4, 1.58, 4.33, 0.49023),
    3: (9.99, 2.8, None, 0.4, 2.06, 8.92, 0.49805),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.62171e-03, -1.11145e-04, -4.67554e-06, 2.19677e-07),
    14: (0.0, 1.16177e-03, -1.88087e-04, 1.35738e-05, 0.0),
    15: (18.4011, -9.11143e-03, 1.36723e-03, -7.12965e-06, 0.0),
    16: (0.0, -8.15666e-03, 1.78403e-03, -1.0165e-04, -3.23662e-06),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.105, 0.45, (1.883, 40.8)),  # 1
        (4.324, 2.66, None),
        (-10.868, 0.45, (1.713, 53.9)),
        (21.452, 0.15, None),
        (13.18, 0.91, (1.95906, 17.5)),  # 5
        (74.58, d6, None),
        (0.0, 0.15, None),  # 7: stop
        (6.441, 1.88, (1.651, 56.2)),
        (39.955, 0.15, None),
        (5.474, 2.7, (1.497, 81.5)),  # 10
        (-8.868, 0.4, (1.90366, 31.3)),
        (6.816, 0.79, None),
        (4.0, 2.5, (1.58313, 59.4)),
        (-8.842, d14, None),
        (-11.359, 0.5, (1.5311, 56)),  # 15
        (27.326, d16, None),
        (0.0, 0.6, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
