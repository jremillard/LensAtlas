"""US11435563B2/example-7: zoom lens, 19 elements, 24.72 to 67.89 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d12, d22, d35
    1: (24.72, 2.91, 41.19, 3.86, 21.08, 6.42, 11.03),
    2: (44.01, 2.91, 26.18, 27.58, 8.53, 2.97, 22.11),
    3: (67.89, 2.91, 17.68, 43.23, 1.8, 1.63, 33.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -4.89176e-06, -1.89448e-08, 1.42066e-10, -8.42108e-13, 1.77119e-15),
    19: (0.0, 1.50785e-06, -1.41761e-09, 1.89887e-11, -1.18817e-13, 2.50179e-16),
    29: (0.0, 5.25648e-06, -5.61156e-08, 1.99826e-10, -2.39535e-12, 4.13183e-15),
    32: (0.0, -5.62391e-05, 1.35545e-07, -1.56451e-09, 2.30257e-12, -1.16786e-14),
    33: (0.0, -3.23321e-05, 2.46379e-07, -1.19054e-09, 4.12685e-12, -5.89605e-15),
}  # fmt: skip


def rows(d3, d12, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.006, 2.1, (1.95906, 17.5)),  # 1
        (60.331, 9.01, (1.59522, 67.7)),
        (198.54, d3, None),
        (59.07, 1.35, (1.883, 40.8)),
        (18.104, 9.02, None),  # 5
        (-216.041, 1.3, (1.53775, 74.7)),
        (25.192, 4.55, (1.85478, 24.8)),
        (60.145, 2.45, None),
        (-86.799, 3.31, (1.77057, 44.1)),
        (-33.649, 0.97, None),  # 10
        (-26.699, 1.35, (1.76802, 49.2)),
        (-62.122, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (57.862, 3.64, (1.883, 40.8)),
        (-153.541, 0.15, None),  # 15
        (42.763, 7.57, (1.497, 81.5)),
        (-36.569, 1.4, (1.95375, 32.3)),
        (-1769.678, 2.16, None),
        (-123.208, 1.9, (1.76802, 49.2)),
        (45.45, 0.0, None),  # 20
        (45.45, 2.69, (1.83481, 42.7)),
        (139.787, d22, None),
        (29.547, 6.92, (1.497, 81.5)),
        (-85.458, 0.35, None),
        (59.72, 4.44, (1.59522, 67.7)),  # 25
        (-59.673, 0.15, None),
        (-173.304, 7.74, (1.53775, 74.7)),
        (-18.458, 1.45, (1.854, 40.4)),
        (405.638, 0.15, None),
        (21.79, 3.35, (1.71219, 60.6)),  # 30
        (23.273, 11.55, None),
        (-18.346, 1.7, (1.65793, 49.8)),
        (-73.971, 0.15, None),
        (-500.0, 5.02, (2.0509, 26.9)),
        (-46.069, d35, None),  # 35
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
