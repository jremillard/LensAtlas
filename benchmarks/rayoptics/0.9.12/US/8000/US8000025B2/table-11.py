"""US8000025B2/table-11: zoom lens, 12 elements, 4.301 to 48.286 mm, f/3.29 to 5.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3008, 3.29451, 42.3554, 0.327, 15.8063, 3.7135, 3.9055, 0.88349),
    2: (13.8502, 4.30437, None, 9.1087, 5.0015, 3.6945, 8.4808, 0.875225),
    3: (48.286, 5.08373, None, 19.1281, 1.0, 12.5209, 2.6755, 0.87239),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.0139021, -1.64228e-03, -2.91551e-04, 1.15748e-04, -3.67628e-05, 5.42614e-06, -3.77856e-07, 9.18243e-09),
    20: (0.0, -8.71053e-04, 8.45133e-05, -9.60026e-06, 1.40515e-07, 1.12552e-08, -2.70338e-10, 0.0),
    21: (0.0, -9.33492e-04, 9.55308e-05, -1.40865e-05, 6.99833e-07, -2.23769e-08, 5.21314e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.54, 0.75, (1.84666, 23.8)),  # 1
        (19.974, 0.01, (1.56732, 42.8)),
        (19.974, 2.87, (1.497, 81.6)),
        (119.506, 0.15, None),
        (20.808, 2.172, (1.72916, 54.7)),  # 5
        (68.562, d6, None),
        (41.491, 0.4, (1.883, 40.8)),
        (5.164, 2.916, None),
        (-28.125, 0.4, (1.7725, 49.6)),
        (11.426, 0.286, None),  # 10
        (9.478, 1.611, (1.92286, 20.9)),
        (67.308, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.357, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (7.967, 1.399, (1.80359, 40.8)),
        (29.752, 0.01, (1.56732, 42.8)),
        (29.752, 0.4, (1.84666, 23.8)),
        (5.064, d19, None),
        (11.619, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
