"""US9500840B2/embodiment-1: zoom lens, 12 elements, 4.886 to 17.195 mm, f/1.46 to 2.38. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d2, d8, d19, d21, d25
    1: (4.8862, 1.46326, 42.1837, 0.3, 26.2611, 2.7795, 4.419, 0.627002),
    2: (9.1227, 1.79811, None, 7.8855, 9.4187, 6.4064, 5.1894, 0.642678),
    3: (17.1948, 2.37854, None, 17.2116, 0.3234, 13.8846, 5.5372, 0.625183),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.6865e-05, -2.19939e-08, 1.71056e-09, -1.61048e-11, 5.21813e-14, 0.0, 0.0),
    4: (-0.143006, -7.46957e-05, -4.34096e-07, -1.13634e-08, 1.73729e-10, -2.59994e-12, 0.0, 0.0),
    9: (-0.0984634, -6.88003e-05, 1.27101e-06, -5.27801e-08, 1.03956e-09, 0.0, 0.0, 0.0),
    10: (0.0, 9.49723e-06, 9.67297e-07, -1.08421e-08, -2.16963e-10, 1.4491e-11, 0.0, 0.0),
    18: (0.0, -2.43602e-04, 6.65996e-06, -9.91789e-07, 4.96802e-08, -1.47067e-09, 4.75724e-12, 0.0),
    19: (0.0, 5.29678e-05, -5.32716e-06, 8.32304e-07, -8.4539e-08, 3.34839e-09, -5.9755e-11, 0.0),
    20: (0.0, -2.21595e-04, 1.39952e-05, -1.04586e-06, 6.11792e-08, -1.38011e-09, -1.50683e-11, 1.00919e-12),
    21: (0.0, -2.80965e-04, 9.08046e-06, -3.1043e-07, 2.64379e-08, -7.01895e-10, -1.88682e-11, 1.1006e-12),
    22: (0.0, -7.92215e-04, 6.88113e-05, -2.88618e-06, 7.75972e-08, -8.87695e-10, -2.47039e-17, -1.82676e-19),
}  # fmt: skip


def rows(d2, d8, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.4453, 1.9, (1.83481, 42.7)),  # 1
        (-297.1745, d2, None),
        (111.987, 1.0, (1.805, 41)),
        (8.9938, 5.6842, None),
        (-29.3648, 0.5, (1.59282, 68.6)),  # 5
        (69.2114, 0.1, None),
        (23.4562, 1.73, (2.00272, 19.3)),
        (87.7088, d8, None),
        (12.035, 2.52, (1.60602, 57.4)),
        (-125.1544, 1.7359, None),  # 10
        (9.5288, 1.88, (1.7725, 49.6)),
        (56.2842, 0.01, (1.56732, 42.8)),
        (56.2842, 0.3, (1.74077, 27.8)),
        (6.9253, 2.86, None),
        (0.0, 1.7, None),  # 15: stop
        (-11.503, 0.4, (1.72825, 28.3)),
        (-35.5078, 0.1, None),
        (18.9644, 2.6223, (1.55189, 71.5)),
        (-10.3964, d19, None),
        (16.1873, 1.47, (1.684, 31.3)),  # 20
        (152.0174, d21, None),
        (-14.5416, 0.6, (1.6355, 23.9)),
        (-50.7667, 0.4, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
