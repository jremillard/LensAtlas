"""US12663625B2/example-2: zoom lens, 19 elements, 24.72 to 82.44 mm, f/2.88 to 2.91. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21, d29, d31, d34
    1: (24.72, 2.88, 37.91, 0.8, 21.31, 4.61, 6.01, 1.44, 20.45, 12.29),
    2: (51.54, 2.88, 22.77, 15.93, 7.45, 8.25, 2.38, 1.0, 21.76, 28.41),
    3: (82.44, 2.91, 14.71, 31.22, 2.38, 9.65, 0.98, 1.0, 24.96, 33.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -3.96303e-07, 1.9732e-09, -3.78717e-11, 2.46001e-13, -6.47364e-16),
    20: (0.0, 6.30322e-06, 1.73174e-08, -7.9142e-11, 5.4568e-13, -1.21247e-15),
    28: (0.0, -1.12901e-05, 9.46098e-09, 9.05188e-11, -7.93465e-13, 1.75055e-15),
    29: (0.0, 4.47967e-06, 8.06112e-09, 6.09576e-11, -7.53188e-13, 1.7584e-15),
}  # fmt: skip


def rows(d5, d13, d19, d21, d29, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (143.158, 1.3, (1.85478, 24.8)),  # 1
        (67.213, 7.12, (1.72916, 54.7)),
        (353.144, 0.15, None),
        (77.266, 5.75, (1.6516, 58.5)),
        (529.057, d5, None),  # 5
        (108.525, 0.95, (1.883, 40.8)),
        (22.621, 6.62, None),
        (-142.122, 1.1, (1.59522, 67.7)),
        (24.9, 4.83, (1.85478, 24.8)),
        (276.056, 2.16, None),  # 10
        (-43.571, 3.63, (1.673, 38.3)),
        (-20.609, 1.05, (1.76385, 48.5)),
        (-122.41, d13, None),
        (0.0, 0.4, None),  # 14: stop
        (47.388, 2.54, (2.00069, 25.5)),  # 15
        (143.113, 0.99, None),
        (60.05, 1.1, (1.762, 40.1)),
        (24.033, 7.22, (1.59522, 67.7)),
        (-74.965, d19, None),
        (-22.817, 0.8, (1.77047, 29.7)),  # 20
        (-702.526, d21, None),
        (100.576, 5.02, (1.497, 81.5)),
        (-39.168, 0.2, None),
        (34.767, 5.89, (1.497, 81.5)),
        (-85.582, 0.15, None),  # 25
        (37.147, 5.96, (1.497, 81.5)),
        (-70.169, 0.15, None),
        (-140.008, 1.7, (1.854, 40.4)),
        (663.078, d29, None),
        (72.036, 0.9, (1.6134, 44.3)),  # 30
        (23.393, d31, None),
        (-31.223, 1.15, (1.6134, 44.3)),
        (105.381, 6.15, (2.0033, 28.3)),
        (-58.257, d34, None),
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
