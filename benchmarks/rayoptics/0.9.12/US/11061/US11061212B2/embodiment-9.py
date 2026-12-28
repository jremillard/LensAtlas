"""US11061212B2/embodiment-9: zoom lens, 31 elements, 6.5 to 208 mm, f/1.49 to 2.35. RayOptics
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
STOP = 36

POSITIONS = {  # focal length, F-number, half field, d17, d19, d24, d30, d35
    1: (6.5, 1.49, 40.24, 3.0, 12.47, 210.92, 1.0, 3.62),
    2: (35.0, 1.5, 8.93, 89.95, 11.13, 52.56, 43.4, 33.98),
    3: (208.0, 2.35, 1.51, 211.0, 9.27, 3.0, 6.74, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 5.98074e-07, -2.72683e-10, 2.48726e-13, -1.96454e-16, 3.48792e-20),
    34: (0.0, -5.07951e-08, -2.60772e-10, 6.60695e-13, -6.97143e-16, 2.61525e-19),
}  # fmt: skip


def rows(d17, d19, d24, d30, d35):
    """Surfaces 1 to 58: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1108.609, 4.7, (1.7725, 49.6)),  # 1
        (180.566, 36.35, None),
        (-290.377, 4.5, (1.55, 56.8)),
        (316.732, 0.15, None),
        (274.011, 9.28, (1.71736, 29.5)),  # 5
        (592.672, 9.33, None),
        (-2624.035, 14.0, (1.497, 81.5)),
        (-258.689, 0.2, None),
        (2928.996, 4.4, (1.80518, 25.4)),
        (308.117, 15.0, (1.497, 81.5)),  # 10
        (-565.489, 42.16, None),
        (473.488, 17.08, (1.497, 81.5)),
        (-296.176, 0.15, None),
        (328.8, 12.43, (1.43875, 94.9)),
        (-924.096, 0.15, None),  # 15
        (310.978, 8.64, (1.59522, 67.7)),
        (1546.906, d17, None),
        (557.32, 1.5, (1.7725, 49.6)),
        (44.753, d19, None),
        (200.951, 1.5, (1.72916, 54.7)),  # 20
        (36.419, 10.46, (1.84666, 23.8)),
        (150.211, 6.11, None),
        (-88.791, 1.5, (1.7725, 49.6)),
        (-5588.22, d24, None),
        (5406.3, 6.25, (1.62041, 60.3)),  # 25
        (-128.657, 0.15, None),
        (155.385, 11.11, (1.48749, 70.2)),
        (-76.102, 0.09, None),
        (-81.121, 1.6, (1.80518, 25.4)),
        (-191.018, d30, None),  # 30
        (134.313, 1.6, (1.80518, 25.4)),
        (70.723, 9.3, (1.48749, 70.2)),
        (-576.656, 0.15, None),
        (90.119, 7.65, (1.62041, 60.3)),
        (-557.289, d35, None),  # 35
        (0.0, 2.98, None),  # 36: stop
        (-110.163, 1.4, (1.788, 47.4)),
        (17.712, 7.31, (1.85478, 24.8)),
        (222.698, 1.4, (1.788, 47.4)),
        (108.54, 5.93, None),  # 40
        (-32.406, 19.74, (1.7725, 49.6)),
        (110.04, 8.4, None),
        (-63.052, 1.5, (1.53775, 74.7)),
        (51005.999, 6.8, (1.64, 60.1)),
        (-35.174, 3.0, None),  # 45
        (262.676, 1.5, (2.001, 29.1)),
        (43.269, 8.21, (1.51633, 64.1)),
        (-110.818, 0.2, None),
        (97.578, 7.0, (1.497, 81.5)),
        (-70.108, 0.2, None),  # 50
        (47.461, 9.23, (1.43875, 94.9)),
        (-62.8, 1.0, None),
        (-124.668, 1.5, (2.00069, 25.5)),
        (76.247, 5.0, (1.85896, 22.7)),
        (-168.604, 8.0, None),  # 55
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
