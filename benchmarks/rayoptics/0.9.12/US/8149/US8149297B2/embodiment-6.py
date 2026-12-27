"""US8149297B2/embodiment-6: zoom lens, 12 elements, 4.3 to 48.297 mm, f/3.3 to 5.09. RayOptics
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
    1: (4.3003, 3.30034, 42.2415, 0.3385, 15.7811, 3.8693, 3.7803, 0.882545),
    2: (13.8516, 4.30939, None, 9.0743, 4.9408, 3.7207, 8.4872, 0.876001),
    3: (48.2969, 5.0891, None, 19.1391, 1.0, 12.5542, 2.648, 0.876249),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.12407, -1.65034e-03, -2.63288e-04, 1.09388e-04, -3.79097e-05, 5.75503e-06, -3.50589e-07, 2.34044e-09),
    20: (0.0, -8.55641e-04, 8.74534e-05, -9.57579e-06, 1.53163e-07, 1.18612e-08, -3.07707e-10, 0.0),
    21: (0.0, -9.31885e-04, 9.85909e-05, -1.39087e-05, 7.02514e-07, -2.23761e-08, 5.33044e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.544, 0.75, (1.84666, 23.8)),  # 1
        (19.987, 0.01, (1.56732, 42.8)),
        (19.987, 2.87, (1.497, 81.6)),
        (120.239, 0.142, None),
        (20.774, 2.172, (1.72916, 54.7)),  # 5
        (67.871, d6, None),
        (41.357, 0.4, (1.883, 40.8)),
        (5.152, 2.915, None),
        (-27.955, 0.4, (1.7725, 49.6)),
        (11.372, 0.286, None),  # 10
        (9.425, 1.611, (1.92286, 20.9)),
        (65.841, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.35, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (7.934, 1.399, (1.80359, 40.8)),
        (31.146, 0.01, (1.56732, 42.8)),
        (31.146, 0.4, (1.84666, 23.8)),
        (5.058, d19, None),
        (11.63, 1.578, (1.51835, 70.3)),  # 20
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
