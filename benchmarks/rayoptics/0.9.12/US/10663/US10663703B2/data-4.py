"""US10663703B2/data-4: zoom lens, 21 elements, 28.84 to 77.8 mm, f/2.06. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d36
    1: (28.84, 2.06, 36.87, 3.47, 16.63, 7.83, 15.28),
    2: (44.96, 2.06, 25.7, 18.39, 8.99, 3.44, 23.29),
    3: (77.8, 2.06, 15.54, 35.68, 1.85, 1.0, 33.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.39158e-06, -9.82898e-10, 2.69004e-12, -1.15093e-15, 6.67612e-18),
    20: (0.0, 2.9907e-06, -2.29872e-09, -1.18958e-12, 3.78487e-15, -2.25763e-18),
    31: (0.0, -1.47587e-05, -1.30088e-08, 2.79729e-11, -7.52442e-14, 1.40883e-16),
}  # fmt: skip


def rows(d5, d15, d23, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (185.69, 2.1, (1.89286, 20.4)),  # 1
        (102.616, 5.96, (1.59522, 67.7)),
        (506.983, 0.15, None),
        (60.547, 6.61, (1.76385, 48.5)),
        (145.49, d5, None),  # 5
        (196.972, 1.4, (1.883, 40.8)),
        (23.897, 8.29, None),
        (-66.605, 1.1, (1.59282, 68.6)),
        (27.915, 4.65, (1.90366, 31.3)),
        (94.203, 0.5, None),  # 10
        (115.549, 8.99, (1.72825, 28.5)),
        (-23.106, 1.1, (1.883, 40.8)),
        (-77.496, 3.91, None),
        (-25.285, 1.2, (1.95375, 32.3)),
        (-39.935, d15, None),  # 15
        (0.0, 0.3, None),  # 16: stop
        (57.217, 5.76, (1.804, 46.6)),
        (-14821.675, 0.15, None),
        (48.154, 8.94, (1.7725, 49.5)),
        (-101.713, 5.94, None),  # 20
        (-56.728, 1.4, (1.85025, 30.1)),
        (29.702, 7.73, (1.497, 81.5)),
        (318.842, d23, None),
        (46.088, 5.77, (1.497, 81.5)),
        (-2453.348, 0.15, None),  # 25
        (44.616, 6.25, (1.59522, 67.7)),
        (-342.571, 0.25, None),
        (40.473, 1.4, (2.001, 29.1)),
        (33.629, 9.25, (1.497, 81.5)),
        (-70.003, 0.15, None),  # 30
        (180.669, 1.4, (1.854, 40.4)),
        (24.228, 3.96, (1.48749, 70.2)),
        (38.371, 6.68, None),
        (-35.992, 1.4, (1.59522, 67.7)),
        (42.748, 6.75, (2.00069, 25.5)),  # 35
        (-218.385, d36, None),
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
