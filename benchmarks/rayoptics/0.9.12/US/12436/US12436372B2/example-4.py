"""US12436372B2/example-4: zoom lens, 23 elements, 103 to 295 mm, f/2.9 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d8, d16, d34, d37, d39
    1: (103.0, 2.9, 11.86, 5.83, 82.31, 6.72, 5.01, 27.9),
    2: (167.33, 2.91, 7.37, 46.3, 41.84, 9.37, 4.2, 26.05),
    3: (295.0, 2.91, 4.19, 87.14, 1.0, 4.67, 9.54, 25.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    41: (0.0, -1.73775e-06, 1.43818e-10, -1.24546e-12, 1.73713e-15, -5.94146e-19),
}  # fmt: skip


def rows(d8, d16, d34, d37, d39):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (318.412, 9.6, (1.48749, 70.2)),  # 1
        (-861.108, 0.5, None),
        (150.245, 12.24, (1.43387, 95.1)),
        (9401.3, 7.0, None),
        (111.079, 14.21, (1.497, 81.5)),  # 5
        (-1731.157, 0.2, None),
        (-1429.819, 2.4, (1.6134, 44.3)),
        (100.324, d8, None),
        (-6502.891, 1.8, (1.58144, 40.8)),
        (58.931, 7.68, None),  # 10
        (-110.449, 1.6, (1.497, 81.5)),
        (198.706, 0.3, None),
        (101.587, 5.82, (1.85478, 24.8)),
        (-370.711, 1.6, None),
        (-131.451, 1.6, (1.76385, 48.5)),  # 15
        (885.349, d16, None),
        (139.669, 5.94, (1.497, 81.5)),
        (-250.111, 0.5, None),
        (79.286, 9.55, (1.497, 81.5)),
        (-110.681, 1.8, (1.7859, 44.2)),  # 20
        (168.957, 0.5, None),
        (67.931, 6.88, (1.497, 81.5)),
        (8851.483, 3.89, None),
        (0.0, 17.94, None),  # 24: stop
        (18059.683, 4.63, (1.84666, 23.8)),  # 25
        (-78.373, 1.5, (1.72342, 38)),
        (50.231, 3.73, None),
        (86.093, 1.5, (1.89286, 20.4)),
        (49.267, 6.22, (1.72916, 54.7)),
        (-265.136, 0.3, None),  # 30
        (77.83, 2.83, (1.804, 46.5)),
        (190.511, 1.5, None),
        (38.86, 2.83, (1.6516, 58.5)),
        (55.133, d34, None),
        (334.84, 2.79, (1.89286, 20.4)),  # 35
        (-158.15, 1.5, (1.7725, 49.6)),
        (46.681, d37, None),
        (57.104, 1.5, (1.755, 52.3)),
        (39.022, d39, None),
        (74.395, 11.11, (1.58313, 59.4)),  # 40
        (-70.264, 8.49, None),
        (-46.66, 1.4, (1.64769, 33.8)),
        (-141.783, 35.45, None),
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
