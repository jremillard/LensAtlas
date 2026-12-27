"""US12061324B2/example-2: zoom lens, 17 elements, 24.72 to 116.383 mm, f/4.07 to 4.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d26, d31
    1: (24.72, 4.07, 43.1295, 1.5, 24.608, 2.869, 14.054, 32.882857),
    2: (49.985, 4.067, None, 19.687, 10.433, 10.044, 6.884, 42.858061),
    3: (116.383, 4.075, None, 47.442, 1.5, 14.916, 2.0, 55.055326),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.63e-06, -9.23e-09, 2.66e-11, -7.08e-14),
    13: (0.0, -1.3e-05, -9.67e-09, -4.06e-11, 0.0),
    27: (0.0, -1.5e-05, 9.99e-09, -2.45e-11, 3.21e-14),
}  # fmt: skip


def rows(d5, d13, d21, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (200.0, 1.2, (1.84944, 22.29)),  # 1
        (112.1433, 7.349, (1.49782, 82.57)),
        (-312.8202, 0.1, None),
        (58.2503, 5.717, (1.59159, 54.5)),
        (133.8691, d5, None),  # 5
        (68.147, 1.05, (1.95375, 32.33)),
        (17.4165, 6.493, None),
        (-50.3582, 1.2, (1.66903, 45.08)),
        (35.8275, 0.1, None),
        (36.5847, 6.379, (1.84706, 22.34)),  # 10
        (-41.5135, 0.788, None),
        (-27.9049, 1.2, (1.61571, 50.69)),
        (-1318.7298, d13, None),
        (42.1309, 3.781, (1.62079, 50.23)),
        (-94.8506, 0.1, None),  # 15
        (0.0, 0.1, None),  # 16: stop
        (39.336, 1.2, (1.93546, 24.49)),
        (18.6516, 5.4, (1.49996, 81.44)),
        (-167.5548, 0.1, None),
        (47.0667, 2.967, (1.59687, 53.64)),  # 20
        (-353.8814, d21, None),
        (-35.3984, 3.883, (1.92286, 20.88)),
        (-18.1059, 1.2, (1.68303, 40.83)),
        (-151.7646, 2.275, None),
        (-61.3676, 1.2, (1.67769, 52.63)),  # 25
        (323.5273, d26, None),
        (128.2898, 5.951, (1.50114, 80.83)),
        (-24.912, 0.1, None),
        (72.704, 7.368, (1.69764, 43.43)),
        (-24.4398, 4.083, (1.89451, 29.27)),  # 30
        (82.682, d31, None),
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
