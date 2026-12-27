"""US12265206B2/example-5: zoom lens, 11 elements, 4.5 to 21.6 mm, f/2.08 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d19
    1: (4.5, 2.08, 50.6, 13.41, 0.4),
    2: (13.05, 3.64, None, 2.6, 8.63),
    3: (21.6, 5.2, None, 0.35, 16.87),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.47374e-04, 1.22538e-06, 1.34899e-08, 1.33362e-09),
    10: (0.0, -5.04208e-04, -2.50613e-05, -1.39196e-06, 4.35507e-10),
    11: (0.0, 7.93148e-05, -1.26384e-05, -1.89698e-06, 7.97661e-08),
}  # fmt: skip


def rows(d8, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-701.401, 1.2, (2.0509, 26.9)),  # 1
        (-76.233, 0.6, (1.58313, 59.4)),
        (13.85, 1.8, None),
        (0.0, 0.7, (1.6968, 55.5)),
        (29.466, 1.68, None),  # 5
        (-16.719, 0.45, (1.6516, 58.5)),
        (11.132, 1.87, (2.0509, 26.9)),
        (49.984, d8, None),
        (0.0, 0.5, None),  # 9: stop
        (9.3, 1.7, (1.6935, 53.2)),  # 10
        (21.612, 0.15, None),
        (7.398, 3.37, (1.497, 81.5)),
        (-8.308, 0.15, None),
        (67.261, 0.45, (1.89286, 20.4)),
        (7.601, 1.05, None),  # 15
        (8.027, 3.37, (1.738, 32.3)),
        (-165.697, 1.03, None),
        (-4.433, 0.45, (1.60311, 60.6)),
        (-16.535, d19, None),
        (26.723, 1.16, (1.90366, 31.3)),  # 20
        (-54.872, 0.9, None),
        (0.0, 0.5, (1.52, 61.4)),
        (0.0, 2.12, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
