"""US11835698B2/example-2: zoom lens, 12 elements, 28.84 to 67.9 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d6, d8, d17, d19, d23
    1: (28.84, 2.91, 32.68, 57.92, 8.29, 3.9, 2.47, 14.87, 13.5),
    2: (39.96, 2.91, 27.27, 33.76, 6.33, 5.86, 1.63, 17.32, 19.41),
    3: (67.9, 2.91, 17.67, 0.9, 1.87, 10.33, 6.57, 17.42, 26.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, -1.19984e-04, 9.66918e-07, -6.32003e-09, 2.49515e-11, -3.98821e-14),
    21: (0.0, -9.93325e-05, 8.27469e-07, -4.58548e-09, 1.54002e-11, -2.18663e-14),
}  # fmt: skip


def rows(d4, d6, d8, d17, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-531.035, 1.75, (1.7725, 49.6)),  # 1
        (37.215, 8.97, None),
        (55.848, 2.67, (1.92286, 18.9)),
        (75.855, d4, None),
        (48.808, 3.2, (1.91082, 35.3)),  # 5
        (215.861, d6, None),
        (834.033, 2.75, (1.59349, 67)),
        (-76.184, d8, None),
        (42.644, 6.59, (1.497, 81.5)),
        (-32.646, 1.15, (1.85478, 24.8)),  # 10
        (9510.014, 4.24, None),
        (0.0, 3.41, None),  # 12: stop
        (-30.593, 1.15, (1.59551, 39.2)),
        (26.646, 7.19, (1.497, 81.5)),
        (-42.944, 0.15, None),  # 15
        (173.357, 3.42, (2.001, 29.1)),
        (-48.634, d17, None),
        (9944.835, 0.75, (1.8061, 33.3)),
        (57.905, d19, None),
        (-32.063, 2.0, (1.5311, 55.9)),  # 20
        (-348.66, 0.15, None),
        (161.07, 2.41, (1.92286, 20.9)),
        (-200.0, d23, None),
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
