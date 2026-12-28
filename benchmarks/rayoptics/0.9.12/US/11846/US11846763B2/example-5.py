"""US11846763B2/example-5: zoom lens, 26 elements, 30.5 to 585.58 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d6, d17, d23, d26, d31, d34, d39, d42, d45
    1: (30.5, 4.0, 35.35, 1.2, 82.16, 5.5, 13.49, 2.28, 21.2, 5.14, 3.82, 32.71),
    2: (300.82, 6.76, 4.11, 121.18, 8.59, 14.07, 4.92, 5.17, 21.2, 20.71, 8.56, 75.95),
    3: (585.58, 8.0, 2.12, 140.76, 2.79, 16.99, 2.0, 4.43, 61.71, 7.87, 16.02, 94.93),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, -1.50048e-07, 2.39227e-10, 1.03096e-12),
}  # fmt: skip


def rows(d6, d17, d23, d26, d31, d34, d39, d42, d45):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.8, None),  # 1
        (223.328, 4.0, (1.8061, 33.3)),
        (132.423, 11.89, (1.497, 81.5)),
        (-1247.019, 0.2, None),
        (122.522, 8.19, (1.497, 81.5)),  # 5
        (499.314, d6, None),
        (187.138, 2.4, (1.8919, 37.1)),
        (27.309, 10.6, None),
        (-142.381, 2.0, (1.8919, 37.1)),
        (124.731, 0.2, None),  # 10
        (58.038, 9.59, (1.84666, 23.8)),
        (-55.64, 0.7, None),
        (-50.906, 2.01, (1.8919, 37.1)),
        (119.208, 0.2, None),
        (67.622, 6.01, (1.72825, 28.5)),  # 15
        (-107.389, 2.01, (1.90366, 31.3)),
        (249.755, d17, None),
        (0.0, 1.5, None),  # 18: stop
        (48.129, 4.04, (1.78472, 25.7)),
        (-1118.112, 0.2, None),  # 20
        (26.402, 5.86, (1.497, 81.5)),
        (785.851, 2.38, (1.85478, 24.8)),
        (26.82, d23, None),
        (-98.798, 3.83, (1.60738, 56.8)),
        (-28.13, 1.3, (1.59522, 67.7)),  # 25
        (282.952, d26, None),
        (105.994, 3.98, (1.72, 46)),
        (-68.403, 0.2, None),
        (51.096, 6.32, (1.59522, 67.7)),
        (-37.214, 1.5, (1.90366, 31.3)),  # 30
        (-155.337, d31, None),
        (-98.441, 4.86, (1.84666, 23.8)),
        (-21.653, 1.3, (1.8061, 33.3)),
        (76.5, d34, None),
        (97.831, 1.6, (1.80518, 25.4)),  # 35
        (51.214, 4.96, (1.53172, 48.8)),
        (-202.579, 0.2, None),
        (95.176, 3.5, (1.51633, 64.1)),
        (-244.547, d39, None),
        (912.738, 1.6, (1.90366, 31.3)),  # 40
        (42.335, 1.77, (1.74077, 27.8)),
        (48.385, d42, None),
        (128.54, 1.6, (1.53775, 74.7)),
        (42.172, 5.08, (1.74077, 27.8)),
        (444.091, d45, None),  # 45
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.13, None),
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
