"""US10451858B2/table-2: zoom lens, 15 elements, 10.3 to 67.9 mm, f/3.64 to 5.81. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d24, d26
    1: (10.29976, 3.64, 39.73502, 1.8, 25.02141, 4.80996, 5.25391, 13.250978),
    2: (39.99987, 5.06, None, 24.1811, 7.23672, 3.66893, 21.84636, 13.251483),
    3: (67.89953, 5.81, None, 32.41506, 2.58202, 5.14775, 28.4037, 13.251768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.9998, 2.80199e-05, -2.77907e-07, 2.2472e-09, -8.56636e-12),
    13: (0.7623, -2.39838e-05, -7.89804e-08, 2.79454e-09, 0.0),
    21: (-1.1893, -9.56775e-06, -6.24519e-07, 1.01416e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.9435, 1.6, (1.84666, 23.8)),  # 1
        (57.9139, 4.6578, (1.6968, 55.52)),
        (-430.8049, 0.1, None),
        (49.1887, 3.5211, (1.6968, 55.52)),
        (158.0589, d5, None),  # 5
        (504.4641, 0.08, (1.56093, 36.64)),
        (234.1101, 1.0, (1.83481, 42.73)),
        (9.4881, 5.5305, None),
        (-17.0787, 0.9276, (1.741, 52.76)),
        (-1027.3916, 1.0145, None),  # 10
        (34.5727, 2.6835, (1.80809, 22.74)),
        (-53.1261, d12, None),
        (24.3966, 1.653, (1.58887, 61.13)),
        (296.0192, d14, None),
        (0.0, 1.5, None),  # 15: stop
        (17.396, 0.9, (1.883, 40.66)),
        (11.0, 2.8505, (1.49782, 82.57)),
        (-48.0307, 1.5, None),
        (12.4669, 2.838, (1.48749, 70.32)),
        (-14.1721, 0.9, (1.85108, 40.12)),  # 20
        (-35.5823, 0.1, None),
        (19.0885, 0.9, (1.883, 40.66)),
        (7.1245, 1.8774, (1.62004, 36.4)),
        (8.9496, d24, None),
        (-30.0, 3.65, (1.6968, 55.52)),  # 25
        (-19.7882, d26, None),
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
