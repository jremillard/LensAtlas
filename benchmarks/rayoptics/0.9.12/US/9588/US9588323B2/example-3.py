"""US9588323B2/example-3: zoom lens, 30 elements, 25 to 125 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d30, d33
    1: (25.0, 2.9, 29.42, 5.06, 61.26, 13.03),
    2: (125.0, 2.9, 6.44, 69.93, 4.31, 5.11),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.24561e-07, 1.57696e-11, -7.634e-15, 2.6061e-19, 7.57405e-22, -2.59399e-25, 2.88441e-29),
    8: (0.0, 2.55069e-07, -1.06432e-12, 3.64496e-17, -1.94551e-18, 3.73889e-22, 9.60854e-26, -3.6045e-29),
}  # fmt: skip


def rows(d20, d30, d33):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1979.818, 4.5, (1.7725, 49.6)),  # 1
        (70.525, 21.88, None),
        (-3055.585, 4.2, (1.6516, 58.5)),
        (188.714, 1.03, None),
        (133.087, 9.11, (1.80809, 22.8)),  # 5
        (292.822, 6.7, None),
        (343.324, 8.22, (1.48749, 70.2)),
        (-1991.554, 0.2, None),
        (303.045, 3.7, (1.801, 35)),
        (152.43, 1.87, None),  # 10
        (150.15, 17.88, (1.43875, 94.9)),
        (-221.66, 12.65, None),
        (183.835, 14.06, (1.497, 81.5)),
        (-295.875, 3.02, None),
        (189.117, 3.5, (1.801, 35)),  # 15
        (86.018, 3.01, None),
        (91.895, 23.23, (1.43875, 94.9)),
        (-178.243, 0.2, None),
        (837.656, 10.02, (1.618, 63.3)),
        (-192.409, d20, None),  # 20
        (44.745, 2.0, (1.7725, 49.6)),
        (33.1, 9.62, None),
        (-84.409, 2.0, (1.60311, 60.6)),
        (43.048, 8.37, None),
        (-64.638, 5.11, (1.72047, 34.7)),  # 25
        (-35.52, 1.0, None),
        (-35.96, 2.0, (1.618, 63.3)),
        (245.97, 0.2, None),
        (81.539, 5.36, (1.72047, 34.7)),
        (-301.495, d30, None),  # 30
        (-80.318, 1.7, (1.7725, 49.6)),
        (147.269, 4.28, (1.84666, 23.8)),
        (-700.231, d33, None),
        (0.0, 2.7, None),  # 34: stop
        (-3324.834, 5.46, (1.788, 47.4)),  # 35
        (-112.653, 0.2, None),
        (170.71, 6.35, (1.788, 47.4)),
        (-1331.881, 0.2, None),
        (81.25, 9.47, (1.788, 47.4)),
        (-107.619, 1.94, (1.84666, 23.8)),  # 40
        (99.831, 0.2, None),
        (53.636, 4.92, (1.788, 47.4)),
        (80.971, 14.67, None),
        (81.558, 6.14, (1.48749, 70.2)),
        (-65.771, 1.7, (1.7725, 49.6)),  # 45
        (84.473, 25.14, None),
        (124.257, 6.57, (1.80809, 22.8)),
        (-61.573, 2.98, None),
        (-66.888, 1.7, (1.883, 40.8)),
        (37.054, 8.97, (1.48749, 70.2)),  # 50
        (-75.976, 0.2, None),
        (44.053, 13.15, (1.48749, 70.2)),
        (-35.873, 1.7, (1.72047, 34.7)),
        (54.692, 0.19, None),
        (42.881, 8.83, (1.48749, 70.2)),  # 55
        (-107.414, 50.01, None),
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
