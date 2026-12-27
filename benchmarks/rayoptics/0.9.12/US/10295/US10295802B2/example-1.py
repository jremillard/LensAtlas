"""US10295802B2/example-1: zoom lens, 18 elements, 7.3 to 14.031 mm, f/1.97 to 2.99. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d10, d13, d27, d34
    1: (7.3, 1.967, 63.7, 15.37, 7.724, 0.5, 15.42975),
    2: (9.9, 2.382, None, 7.338, 5.52, 9.5, 15.429831),
    3: (14.031, 2.986, None, 1.24, 3.352, 22.934, 15.429622),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.1452, -1.9119e-05, 1.7142e-07, -5.483e-10, 9.1544e-13, -6.5441e-16),
    4: (-1.5491, 1.7766e-05, 6.3967e-07, -4.2627e-09, 1.7518e-11, -4.1823e-14),
    23: (0.0, 4.1558e-05, 1.7862e-07, -2.8046e-09, 7.1475e-11, 0.0),
    24: (0.0, 8.5865e-05, 3.832e-07, -6.5118e-09, 9.7933e-11, 0.0),
    28: (0.0, -4.2991e-05, -1.9973e-07, 7.5589e-10, -2.0666e-12, 0.0),
    34: (0.0, 1.5891e-05, -1.9482e-07, 5.3162e-11, -1.1083e-12, -3.1247e-14),
}  # fmt: skip


def rows(d10, d13, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.469, 2.5, (1.72916, 54.68)),  # 1
        (22.0, 6.582, None),
        (14.379, 2.8, (1.497, 81.54)),
        (6.982, 6.318, None),
        (18.956, 1.5, (1.883, 40.76)),  # 5
        (12.192, 9.033, None),
        (-57.928, 1.15, (1.497, 81.54)),
        (20.683, 0.1, None),
        (18.969, 3.398, (1.90366, 31.32)),
        (47.795, d10, None),  # 10
        (49.077, 0.7, (1.90366, 31.32)),
        (15.623, 3.721, (1.762, 40.1)),
        (-50.213, d13, None),
        (0.0, 3.033, None),  # 14: stop
        (-268.899, 3.776, (1.497, 81.54)),  # 15
        (-17.125, 0.1, None),
        (-17.544, 0.7, (1.90366, 31.32)),
        (121.455, 0.26, None),
        (26.173, 3.386, (1.8081, 22.76)),
        (-40.802, 0.306, None),  # 20
        (-34.402, 0.7, (1.883, 40.76)),
        (40.587, 0.5, None),
        (19.315, 2.754, (1.497, 81.54)),
        (-106.534, 0.1, None),
        (34.261, 0.7, (1.883, 40.76)),  # 25
        (12.578, 5.939, (1.497, 81.54)),
        (-18.203, d27, None),
        (33.75, 4.0, (1.497, 81.54)),
        (-38.814, 1.5, None),
        (-50.0, 0.7, (1.6968, 55.53)),  # 30
        (29.032, 7.0, (1.497, 81.54)),
        (-18.88, 0.1, None),
        (37.523, 1.2, (1.6935, 53.18)),
        (15.442, d34, None),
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
