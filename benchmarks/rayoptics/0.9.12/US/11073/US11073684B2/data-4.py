"""US11073684B2/data-4: zoom lens, 11 elements, 18.58 to 53.38 mm, f/3.64 to 5.29. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d17, d19, d21
    1: (18.58, 3.64, 28.28, 1.1, 13.62, 3.76, 7.27, 18.85),
    2: (28.13, 4.15, 19.57, 11.98, 7.35, 3.2, 8.05, 25.06),
    3: (53.38, 5.29, 10.61, 27.44, 0.82, 1.1, 9.93, 41.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.2191e-05, -4.30589e-08, 3.99751e-10, -1.18058e-11),
    17: (0.0, 1.10442e-04, -7.36507e-07, 2.7019e-08, -1.59983e-10),
    18: (0.0, -9.4511e-04, 2.24365e-05, -3.76588e-07, 3.00125e-09),
    19: (0.0, -1.31918e-03, 2.72203e-05, -5.61796e-07, 4.26501e-09),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.0, 1.48, (1.84666, 23.8)),  # 1
        (41.418, 4.76, (1.713, 53.9)),
        (203.27, d3, None),
        (36.287, 1.0, (1.95375, 32.3)),
        (9.913, 4.91, None),  # 5
        (-42.835, 1.1, (1.76802, 49.2)),
        (37.51, 0.1, None),
        (20.227, 2.84, (1.92286, 20.9)),
        (-4006.687, d9, None),
        (0.0, 1.83, (1.59282, 68.6)),  # 10
        (-23.12, 1.5, None),
        (0.0, 2.18, None),  # 12: stop
        (22.78, 4.7, (1.53775, 74.7)),
        (-9.334, 1.0, (1.80518, 25.4)),
        (-17.675, 0.57, None),  # 15
        (-9.5, 2.9, (1.834, 37.2)),
        (-9.226, d17, None),
        (14.158, 1.0, (1.85135, 40.1)),
        (7.73, d19, None),
        (33.857, 2.83, (1.58144, 40.8)),  # 20
        (-603.167, d21, None),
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
