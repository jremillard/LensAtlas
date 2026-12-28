"""US8928798B2/embodiment-2: zoom lens, 28 elements, 8.5 to 850 mm, f/1.89 to 4.4. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d25, d28
    1: (8.5, 1.89, 32.91, 2.91, 276.47, 5.5, 6.13),
    2: (300.01, 1.89, 1.05, 179.16, 50.88, 45.82, 15.15),
    3: (850.0, 4.4, 0.37, 188.63, 2.0, 76.23, 24.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (-0.00000000193036, 1.73888e-06, -2.78365e-11, 2.54877e-13, 1.62184e-16, 3.58419e-19),
    19: (0.0, 1.65947e-07, -5.21983e-10, 1.08264e-13, -1.63677e-17, 7.15837e-21),
    25: (0.0, 2.5789e-06, 7.03629e-10, 9.74103e-14, -3.76977e-16, 3.6783e-19),
}  # fmt: skip


def rows(d10, d17, d25, d28):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5330.746, 6.0, (1.834, 37.2)),  # 1
        (338.681, 2.0, None),
        (342.673, 24.5, (1.43387, 95.1)),
        (-679.315, 24.51, None),
        (324.458, 23.0, (1.43387, 95.1)),  # 5
        (-1112.693, 0.1, None),
        (265.263, 16.0, (1.43387, 95.1)),
        (915.734, 1.0, None),
        (188.489, 16.0, (1.497, 81.5)),
        (391.195, d10, None),  # 10
        (-731.335, 2.2, (2.0033, 28.3)),
        (46.185, 10.5, None),
        (-39.331, 1.5, (1.7725, 49.6)),
        (77.076, 1.5, None),
        (121.994, 6.8, (1.95906, 17.5)),  # 15
        (-80.72, 2.0, (1.755, 52.3)),
        (-150.693, d17, None),
        (58.511, 13.0, (1.497, 81.5)),
        (249.55, 0.25, None),
        (71.594, 13.2, (1.43875, 94.9)),  # 20
        (-910.827, 0.35, None),
        (641.7, 2.0, (1.84666, 23.8)),
        (98.964, 1.2, None),
        (69.849, 11.0, (1.497, 81.5)),
        (-122.193, d25, None),  # 25
        (155.414, 1.4, (1.883, 40.8)),
        (42.266, 4.5, (1.80809, 22.8)),
        (75.275, d28, None),
        (0.0, 5.0, None),  # 29: stop
        (-55.43, 1.4, (1.883, 40.8)),  # 30
        (49.096, 5.1, (1.80809, 22.8)),
        (-83.068, 3.0, None),
        (-1015.869, 3.3, (1.80809, 22.8)),
        (-85.361, 1.7, (1.883, 40.8)),
        (59.434, 4.0, None),  # 35
        (-114.183, 2.0, (1.72047, 34.7)),
        (59.699, 9.0, (1.51633, 64.1)),
        (-81.574, 0.2, None),
        (970.953, 14.0, (1.62041, 60.3)),
        (-113.147, 4.0, None),  # 40
        (103.807, 6.33, (1.54072, 47.2)),
        (-79.463, 1.0, None),
        (91.014, 2.0, (1.883, 40.8)),
        (34.294, 7.3, (1.51633, 64.1)),
        (-326.746, 1.0, None),  # 45
        (61.735, 6.85, (1.51633, 64.1)),
        (-94.902, 2.0, (1.834, 37.2)),
        (53.141, 0.85, None),
        (49.2, 5.34, (1.51633, 64.1)),
        (-54.182, 5.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 10.0, None),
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
