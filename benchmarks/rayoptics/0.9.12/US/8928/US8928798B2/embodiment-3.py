"""US8928798B2/embodiment-3: zoom lens, 28 elements, 8.7 to 843.9 mm, f/1.85 to 4.34. RayOptics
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
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d10, d17, d26, d29
    1: (8.7, 1.85, 32.3, 3.82, 276.69, 1.68, 2.13),
    2: (313.78, 1.85, 1.0, 180.52, 51.26, 35.93, 16.62),
    3: (843.9, 4.34, 0.37, 189.82, 2.0, 40.51, 52.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0000000602761, 8.40969e-07, -5.2805e-12, -9.10004e-13, 1.9661e-15, -1.40301e-18),
    19: (0.0, -2.6164e-07, -4.11879e-10, -6.9521e-16, 1.37735e-16, -3.50421e-20),
    26: (0.0, 2.83507e-06, 1.23175e-09, -9.14652e-13, 1.21648e-15, -5.10523e-19),
}  # fmt: skip


def rows(d10, d17, d26, d29):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7630.626, 6.0, (1.834, 37.2)),  # 1
        (337.51, 2.0, None),
        (359.935, 25.8, (1.43387, 95.1)),
        (-629.848, 24.58, None),
        (293.049, 23.4, (1.43387, 95.1)),  # 5
        (-1627.68, 0.1, None),
        (268.549, 16.0, (1.43387, 95.1)),
        (958.865, 1.0, None),
        (198.948, 16.1, (1.497, 81.5)),
        (453.267, d10, None),  # 10
        (-533.583, 2.2, (2.0033, 28.3)),
        (44.102, 10.87, None),
        (-51.993, 1.5, (1.7725, 49.6)),
        (107.645, 7.0, (1.95906, 17.5)),
        (-78.251, 1.55, None),  # 15
        (-55.414, 2.0, (1.755, 52.3)),
        (-143.977, d17, None),
        (63.236, 13.2, (1.497, 81.5)),
        (342.849, 0.1, None),
        (74.271, 13.34, (1.497, 81.5)),  # 20
        (-411.922, 0.1, None),
        (193.04, 7.17, (1.497, 81.5)),
        (-226.857, 2.0, (1.84666, 23.8)),
        (188.069, 1.0, None),
        (204.799, 5.2, (1.497, 81.5)),  # 25
        (-148.261, d26, None),
        (-341.69, 1.4, (1.883, 40.8)),
        (58.789, 5.0, (1.80809, 22.8)),
        (290.522, d29, None),
        (0.0, 5.0, None),  # 30: stop
        (-42.293, 1.4, (1.883, 40.8)),
        (697.162, 4.65, (1.80809, 22.8)),
        (-49.457, 1.0, None),
        (311.839, 3.73, (1.80809, 22.8)),
        (1114.949, 1.75, (1.883, 40.8)),  # 35
        (69.569, 5.0, None),
        (-32247.12, 5.0, (1.62004, 36.3)),
        (98.528, 3.0, None),
        (970.953, 14.0, (1.62041, 60.3)),
        (-66.38, 6.0, None),  # 40
        (0.0, 4.19, (1.48749, 70.2)),
        (-96.079, 1.0, None),
        (106.112, 1.8, (1.883, 40.8)),
        (40.213, 6.0, (1.48749, 70.2)),
        (-592.879, 1.0, None),  # 45
        (241.888, 5.8, (1.48749, 70.2)),
        (-38.238, 1.6, (1.834, 37.2)),
        (-185.566, 0.45, None),
        (92.328, 5.91, (1.48749, 70.2)),
        (-47.411, 5.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 12.0, None),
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
