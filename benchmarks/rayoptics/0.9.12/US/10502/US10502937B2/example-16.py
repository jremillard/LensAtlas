"""US10502937B2/example-16: zoom lens, 12 elements, 4.25 to 62.42 mm, f/1.63 to 3.57. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d13, d18, d20
    1: (4.25, 1.63, 42.195, 0.6, 42.26, 12.99, 1.88, 8.34),
    2: (16.28, 2.7, None, 24.32, 18.55, 4.0, 5.49, 13.71),
    3: (62.42, 3.57, None, 41.59, 1.27, 1.2, 12.74, 9.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 3.18725e-05, -3.12895e-07, 8.06106e-10),
    9: (0.0, -8.07435e-05, -1.88676e-07, 1.16509e-09),
    14: (0.0, -1.69703e-05, 0.0, 0.0),
    15: (0.0, 2.65035e-05, 0.0, 0.0),
    19: (0.0, 6.59515e-05, 0.0, 0.0),
    20: (0.0, 7.16179e-05, 0.0, 0.0),
    21: (0.0, 4.66141e-05, 8.70629e-07, 0.0),
    22: (0.0, 3.82979e-04, -2.0649e-06, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.298, 1.6, (2.001, 29.13)),  # 1
        (39.492, 9.65, (1.58313, 59.38)),
        (322.982, 0.25, None),
        (43.084, 6.45, (1.72916, 54.68)),
        (212.979, d5, None),  # 5
        (187.214, 1.0, (1.7725, 49.6)),
        (9.461, 6.1, None),
        (-24.055, 0.8, (1.861, 37.1)),
        (16.962, 2.37, None),
        (67.86, 1.0, (1.8515, 40.78)),  # 10
        (17.627, 5.3, (2.001, 29.13)),
        (-36.112, d12, None),
        (0.0, d13, None),  # 13: stop
        (16.763, 4.4, (1.7432, 49.34)),
        (-62.938, 5.0, None),  # 15
        (36.776, 1.0, (1.85478, 24.8)),
        (8.799, 4.4, (1.497, 81.54)),
        (-33.85, d18, None),
        (-35.0, 1.0, (1.53071, 55.69)),
        (18.994, d20, None),  # 20
        (10.78, 5.0, (1.53071, 55.69)),
        (-22.176, 1.9, None),
        (0.0, 1.66, (1.51633, 64.14)),
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
