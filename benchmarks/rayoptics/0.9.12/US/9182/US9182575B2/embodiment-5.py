"""US9182575B2/embodiment-5: zoom lens, 7 elements, 4.267 to 20.475 mm, f/2.99 to 6.29. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.2668, 2.99449, 41.0556, 11.8326, 1.7085, 3.9935, 1.02162),
    2: (10.4194, 5.07586, None, 2.5052, 7.7422, 5.4718, 1.02626),
    3: (20.4753, 6.29349, None, 0.15, 23.0251, 1.8315, 1.016562),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.17331e-04, -5.7476e-06, 5.32242e-08, 7.72352e-10, 2.59391e-11, 3.03642e-13, -1.87017e-14),
    2: (-1.47346, 1.50049e-03, 1.66066e-06, 1.22327e-07, -1.49908e-09, -1.13887e-10, 6.9781e-12, 1.72221e-12),
    5: (-0.390818, -1.15574e-04, -1.47326e-07, -5.3048e-07, 6.29464e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.599, 0.3, (1.883, 40.8)),  # 1
        (4.572, 1.87, None),
        (7.15, 1.6, (1.92287, 18.9)),
        (11.328, d4, None),
        (4.236, 2.0, (1.7725, 49.6)),  # 5
        (9.394, 0.5, (1.64769, 33.8)),
        (3.671, 0.48, None),
        (8.251, 0.5, (1.76183, 26.5)),
        (4.053, 2.0, (1.60311, 60.6)),
        (-11.607, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (48.099, 1.6, (1.60311, 60.6)),
        (-28.053, d13, None),
        (0.0, 1.4, (1.51633, 64.1)),
        (0.0, d15, None),  # 15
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
