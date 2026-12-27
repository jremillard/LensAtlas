"""US10502937B2/example-19: zoom lens, 12 elements, 3.95 to 58.01 mm, f/1.63 to 3.52. RayOptics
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
    1: (3.95, 1.63, 44.175, 0.6, 45.34, 12.89, 1.85, 7.52),
    2: (15.13, 2.55, None, 27.08, 18.85, 5.1, 5.45, 11.71),
    3: (58.01, 3.52, None, 44.67, 1.27, 1.2, 13.51, 7.55),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 7.639e-05, -6.59696e-07, 1.82009e-09),
    9: (0.0, -6.09643e-05, -5.94685e-07, 2.45748e-09),
    14: (0.0, -1.95196e-05, 0.0, 0.0),
    15: (0.0, 3.07519e-05, 0.0, 0.0),
    19: (0.0, 5.7095e-05, 0.0, 0.0),
    20: (0.0, 5.6037e-05, 0.0, 0.0),
    21: (0.0, 4.09049e-05, 1.0863e-06, 0.0),
    22: (0.0, 4.67965e-04, -2.27356e-06, 0.0),
}  # fmt: skip


def rows(d5, d12, d13, d18, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.214, 1.6, (2.001, 29.13)),  # 1
        (41.631, 9.7, (1.58313, 59.38)),
        (311.597, 0.25, None),
        (44.015, 6.2, (1.72916, 54.68)),
        (175.043, d5, None),  # 5
        (180.669, 1.0, (1.7725, 49.6)),
        (10.084, 6.65, None),
        (-22.237, 0.8, (1.861, 37.1)),
        (15.411, 2.19, None),
        (59.435, 1.0, (1.8515, 40.78)),  # 10
        (17.312, 5.55, (2.001, 29.13)),
        (-33.745, d12, None),
        (0.0, d13, None),  # 13: stop
        (15.942, 4.4, (1.7432, 49.34)),
        (-57.763, 4.5, None),  # 15
        (39.599, 1.0, (1.85478, 24.8)),
        (8.583, 4.5, (1.497, 81.54)),
        (-37.64, d18, None),
        (-35.253, 1.0, (1.53071, 55.69)),
        (16.567, d20, None),  # 20
        (10.542, 4.98, (1.53071, 55.69)),
        (-18.462, 1.9, None),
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
