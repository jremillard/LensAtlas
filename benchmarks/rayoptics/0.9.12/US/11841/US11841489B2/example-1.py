"""US11841489B2/example-1: zoom lens, 24 elements, 24.74 to 387.9 mm, f/3.6 to 6.5. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d30, d35, d38, d40, d42
    1: (24.74, 3.6, 39.51, 0.8, 41.25, 8.7, 2.75, 26.36, 1.39, 13.32),
    2: (76.74, 5.3, 15.75, 32.19, 24.57, 1.35, 1.32, 26.53, 6.82, 48.47),
    3: (387.9, 6.5, 3.19, 75.34, 1.49, 1.5, 3.4, 26.1, 33.63, 46.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.11258e-06, 2.33796e-10, -1.55382e-11, 4.35749e-14),
    34: (0.0, -1.3508e-05, -6.25836e-09, 0.0, 0.0),
    35: (0.0, 4.06644e-06, -9.27789e-09, 3.24854e-12, 0.0),
    39: (0.0, -1.62256e-05, 6.95891e-08, 0.0, 0.0),
    40: (0.0, -1.69549e-05, 8.34948e-08, -1.23021e-10, 1.79021e-13),
}  # fmt: skip


def rows(d7, d15, d30, d35, d38, d40, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (255.425, 1.6, (1.8707, 40.7)),  # 1
        (85.494, 7.53, (1.43875, 94.7)),
        (-1859.867, 0.15, None),
        (115.473, 4.7, (1.497, 81.5)),
        (757.187, 0.15, None),  # 5
        (81.241, 6.72, (1.53775, 74.7)),
        (1516.193, d7, None),
        (2688.27, 1.0, (1.883, 40.8)),
        (21.226, 7.81, None),
        (-39.142, 0.8, (1.72916, 54.7)),  # 10
        (81.078, 0.39, None),
        (51.907, 4.85, (1.85478, 24.8)),
        (-48.997, 2.2, None),
        (-23.647, 1.0, (1.59282, 68.6)),
        (-60.312, d15, None),  # 15
        (0.0, 0.5, None),  # 16: stop
        (35.307, 6.08, (1.65412, 39.7)),
        (-52.038, 1.5, (1.59522, 67.7)),
        (-238.158, 1.98, None),
        (44.197, 4.56, (1.48749, 70.2)),  # 20
        (-61.611, 1.3, (1.95375, 32.3)),
        (81.466, 2.78, None),
        (1589.792, 1.2, (2.0509, 26.9)),
        (31.846, 4.93, (1.48749, 70.2)),
        (-84.723, 0.15, None),  # 25
        (42.427, 4.9, (1.6727, 32.1)),
        (-57.733, 2.57, None),
        (-37.849, 2.57, (1.85478, 24.8)),
        (-23.648, 1.2, (1.804, 46.6)),
        (395.421, d30, None),  # 30
        (35.831, 8.43, (1.497, 81.5)),
        (-33.018, 1.2, (2.0509, 26.9)),
        (-92.495, 0.15, None),
        (95.764, 7.09, (1.58313, 59.4)),
        (-30.813, d35, None),  # 35
        (94.522, 3.12, (1.85478, 24.8)),
        (-145.15, 1.0, (1.804, 46.5)),
        (29.187, d38, None),
        (-35.535, 1.2, (1.58313, 59.4)),
        (-390.712, d40, None),  # 40
        (182.834, 2.61, (1.72047, 34.7)),
        (-309.086, d42, None),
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
