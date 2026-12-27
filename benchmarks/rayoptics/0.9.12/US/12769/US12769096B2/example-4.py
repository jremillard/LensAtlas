"""US12769096B2/example-4: zoom lens, 19 elements, 18.54 to 52.02 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d27, d31
    1: (18.54, 4.1, 33.06, 1.77, 15.99, 8.91, 0.94, 18.59),
    2: (28.08, 4.1, None, 8.62, 9.15, 6.25, 5.57, 16.62),
    3: (52.02, 4.1, None, 15.46, 2.31, 1.5, 14.63, 12.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -8.29802e-05, -1.4457e-07, -1.37689e-09, 1.18506e-10, 0.0),
    18: (0.0, -6.29971e-05, 5.51771e-08, -1.54404e-09, 1.16279e-10, 0.0),
    23: (0.0, -4.12727e-05, 1.28381e-08, 1.06216e-09, -6.82156e-12, 0.0),
    27: (0.0, 2.67715e-05, 5.01729e-09, 4.74863e-10, 1.6125e-12, -1.69264e-14),
}  # fmt: skip


def rows(d5, d12, d22, d27, d31):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.238, 1.5, (1.94593, 18)),  # 1
        (38.273, 11.17, (1.5229, 77.3)),
        (113.206, 0.16, None),
        (41.159, 6.82, (1.68323, 58.3)),
        (137.188, d5, None),  # 5
        (88.705, 0.54, (1.883, 40.8)),
        (13.931, 7.01, None),
        (-72.031, 0.5, (1.50714, 79.8)),
        (13.174, 3.48, (1.85045, 23.9)),
        (58.614, 4.27, None),  # 10
        (-22.106, 0.5, (1.71878, 55.5)),
        (35.974, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (15.376, 0.95, (1.74392, 52.9)),
        (11.785, 3.99, (1.52498, 76.2)),  # 15
        (-133.417, 0.46, None),
        (50.446, 2.07, (1.58313, 59.4)),
        (-258.104, 0.15, None),
        (-66.55, 1.0, (2.00069, 25.5)),
        (-59.41, 0.5, None),  # 20
        (39.258, 0.7, (1.54072, 47.2)),
        (22.245, d22, None),
        (41.016, 5.13, (1.497, 81.5)),
        (-10.563, 0.98, (1.874, 35.3)),
        (-30.758, 0.91, None),  # 25
        (96.388, 5.76, (1.58313, 59.4)),
        (-15.98, d27, None),
        (-292.3, 1.62, (1.94594, 18)),
        (-40.135, 0.27, None),
        (-30.784, 0.75, (1.883, 40.8)),  # 30
        (22.904, d31, None),
        (74.108, 6.52, (1.60203, 66.7)),
        (-29.576, 0.15, None),
        (-69.016, 1.2, (1.89286, 20.4)),
        (-127.838, 14.72, None),  # 35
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
