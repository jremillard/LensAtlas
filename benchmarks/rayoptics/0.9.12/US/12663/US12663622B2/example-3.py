"""US12663622B2/example-3: zoom lens, 18 elements, 16.646 to 33.748 mm, f/4.52 to 6.66. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (16.6464, 4.52204, 53.3567, 21.0889, 2.6476, 8.3011, 13.4),
    2: (23.7126, 5.41018, None, 10.0595, 2.1578, 9.9207, 21.064),
    3: (33.7484, 6.65977, None, 2.1989, 1.817, 10.04, 33.9549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.362278, -1.03419e-05, -4.28353e-08, 1.31865e-09, -1.51096e-11, 6.52429e-14, -1.02684e-16),
    4: (-0.950528, 2.61201e-05, -3.58785e-07, 1.20063e-08, -1.65948e-10, 9.98254e-13, -2.26681e-15),
    18: (0.0, -6.96842e-05, -2.72178e-09, 2.72327e-09, 2.23474e-11, 0.0, 0.0),
    19: (0.0, 1.77423e-06, -8.19141e-08, -3.97632e-09, 4.81693e-11, -3.57031e-13, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.2783, 1.5, (1.8042, 46.5)),  # 1
        (17.1612, 3.9751, None),
        (22.5736, 3.4, (1.5338, 55.6)),
        (10.6408, 8.6783, None),
        (-58.711, 1.2, (1.59283, 68.6)),  # 5
        (42.335, 0.3191, None),
        (27.7119, 4.1959, (1.6796, 31.6)),
        (-70.1409, d8, None),
        (0.0, 1.4, None),  # 9: stop
        (15.5563, 1.5, (1.77687, 49.5)),  # 10
        (7.4383, 0.01, (1.56732, 42.8)),
        (7.4383, 4.9493, (1.69977, 40.7)),
        (-24.233, 0.842, None),
        (-17.4116, 0.6, (2.001, 29.1)),
        (14.8239, 0.01, (1.56732, 42.8)),  # 15
        (14.8239, 2.9727, (1.497, 81.6)),
        (-48.5478, 0.2, None),
        (75.2259, 6.5088, (1.55332, 71.7)),
        (-13.2281, 0.2, None),
        (330.8196, 1.97, (1.79808, 21.6)),  # 20
        (-43.8064, d21, None),
        (249.3646, 3.9936, (1.94595, 18)),
        (-22.3314, 0.01, (1.56732, 42.8)),
        (-22.3314, 0.6, (1.92119, 24)),
        (22.6618, d25, None),  # 25
        (-65.5935, 8.2174, (1.59283, 68.6)),
        (-13.6778, 0.01, (1.56732, 42.8)),
        (-13.6778, 1.2, (1.82937, 39.4)),
        (-40.5058, d29, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
