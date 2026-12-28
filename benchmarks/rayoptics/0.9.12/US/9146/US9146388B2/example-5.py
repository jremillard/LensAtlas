"""US9146388B2/example-5: zoom lens, 16 elements, 4.1 to 205.01 mm, f/1.85 to 4.95. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d25
    1: (4.1, 1.85, 36.17, 0.5, 46.17, 1.36, 2.0),
    2: (53.68, 3.8, 3.2, 31.47, 9.33, 6.56, 2.66),
    3: (205.01, 4.95, 0.84, 39.22, 0.6, 0.99, 9.23),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0701709, -3.90826e-07, -3.127e-10, 2.28127e-14, 0.0),
    16: (0.372057, -1.1105e-05, 5.67072e-08, 1.36918e-09, -9.50135e-12),
    17: (0.0, 1.26977e-04, 1.9863e-07, 0.0, 0.0),
    22: (-2.73027, 9.65593e-05, 6.44004e-07, 0.0, 0.0),
    28: (5.77093, -1.45305e-04, 4.45854e-06, -1.14937e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d25):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.222, 1.2, (1.80518, 25.4)),  # 1
        (39.278, 5.57, (1.43875, 94.9)),
        (302.358, 0.12, None),
        (43.975, 4.17, (1.43875, 94.9)),
        (188.207, 0.12, None),  # 5
        (43.669, 3.02, (1.4971, 81.6)),
        (104.636, d7, None),
        (59.65, 0.4, (1.95375, 32.3)),
        (7.154, 4.38, None),
        (-27.723, 0.35, (1.883, 40.8)),  # 10
        (32.799, 0.19, None),
        (14.195, 1.63, (2.10205, 16.8)),
        (125.415, 0.35, (1.883, 40.8)),
        (23.609, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (12.547, 3.88, (1.55332, 71.7)),
        (-135.531, 0.15, None),
        (10.103, 2.39, (1.4971, 81.6)),
        (14.67, 0.5, (1.84666, 23.9)),
        (7.97, 0.98, None),  # 20
        (9.559, 3.4, (1.4971, 81.6)),
        (-18.111, d22, None),
        (-1163.591, 0.95, (1.95906, 17.5)),
        (-17.454, 0.45, (1.883, 40.8)),
        (8.855, d25, None),  # 25
        (0.0, 7.5, (1.6968, 55.5)),
        (0.0, 2.36, None),
        (21.027, 2.62, (1.4971, 81.6)),
        (-6.38, 0.45, (2.001, 29.1)),
        (-8.901, 4.97, None),  # 30
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
