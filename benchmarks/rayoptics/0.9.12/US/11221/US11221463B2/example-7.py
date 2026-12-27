"""US11221463B2/example-7: zoom lens, 14 elements, 8.15 to 24.68 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d10, d20
    1: (8.15, 4.08, 57.71, 27.94, 13.5, 0.5),
    2: (14.18, 4.08, None, 11.36, 8.11, 14.28),
    3: (24.68, 4.08, None, 2.0, 6.07, 38.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.43865e-05, -3.68079e-08, 2.55895e-10, -8.1617e-13),
    5: (-0.797, -4.95879e-05, -4.41855e-08, -5.29346e-12, 1.13819e-12),
    9: (0.0, 3.69569e-06, 9.04789e-08, 0.0, 0.0),
    10: (0.0, 2.51498e-05, 9.2358e-08, 0.0, 0.0),
    12: (0.0, 5.82681e-06, 3.41682e-08, -7.95438e-12, 0.0),
    13: (0.0, 2.15542e-05, -1.29386e-08, -2.24696e-10, 0.0),
    21: (0.0, 4.58794e-06, -1.40579e-08, 0.0, 0.0),
    22: (0.0, 2.55308e-05, -5.81351e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d10, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.399, 2.4, (1.7725, 49.6)),  # 1
        (19.618, 0.15, (1.62992, 35)),
        (15.962, 2.92, None),
        (16.911, 2.5, (1.7432, 49.34)),
        (9.274, 11.8, None),  # 5
        (-22.655, 1.8, (1.437, 95.1)),
        (36.531, 4.65, (1.90043, 37.37)),
        (-100.51, d8, None),
        (23.184, 2.0, (1.55332, 71.68)),
        (40.928, d10, None),  # 10
        (0.0, 1.3, None),  # 11: stop
        (16.91, 5.94, (1.497, 81.54)),
        (-45.954, 1.95, None),
        (23.231, 2.0, (1.437, 95.1)),
        (-133.275, 1.0, (1.816, 46.62)),  # 15
        (22.755, 0.5, None),
        (31.764, 4.0, (1.497, 81.61)),
        (-11.945, 0.9, (1.816, 46.62)),
        (14.153, 3.0, (1.54072, 47.23)),
        (-18.427, d20, None),  # 20
        (49.7, 4.8, (1.4971, 81.56)),
        (-43.151, 1.0, None),
        (-114.851, 1.5, (2.001, 29.13)),
        (1165.189, 16.05, None),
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
