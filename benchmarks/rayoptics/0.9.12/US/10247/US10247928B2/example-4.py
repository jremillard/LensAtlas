"""US10247928B2/example-4: zoom lens, 11 elements, 3.4 to 12.65 mm, f/1.83 to 3.73. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d22
    1: (3.4, 1.83, 47.345, 23.52, 1.0, 1.3, 2.41),
    2: (8.16, 3.02, None, 11.8, 2.16, 13.03, 1.24),
    3: (19.6, 4.29, None, 2.45, 7.86, 17.42, 0.5),
    4: (5.27, 2.38, None, 17.55, 1.32, 7.7, 1.66),
    5: (12.65, 3.73, None, 6.58, 4.12, 16.53, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.5565e-04, 2.62352e-05, -3.64861e-07, 1.8248e-09),
    4: (0.0, -7.56762e-04, 3.04136e-05, -3.34738e-07, 0.0),
    10: (0.0, -9.95882e-05, -1.78724e-07, 0.0, 0.0),
    11: (0.0, 2.1071e-04, 0.0, 0.0, 0.0),
    21: (0.0, -1.0103e-03, 2.40837e-05, -3.70862e-07, 0.0),
    22: (0.0, 1.67185e-04, 4.03221e-05, -9.29003e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.593, 1.0, (1.7432, 49.34)),  # 1
        (8.189, 3.45, None),
        (35.515, 1.2, (1.7432, 49.34)),
        (10.0, 1.94, None),
        (510.37, 0.5, (1.66672, 48.32)),  # 5
        (16.2, 0.3, None),
        (12.563, 1.86, (1.94595, 17.98)),
        (26.827, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (12.983, 3.41, (1.8061, 40.92)),  # 10
        (-24.691, 0.74, None),
        (100.684, 0.5, (1.84666, 23.78)),
        (9.31, 4.3, (1.497, 81.54)),
        (-9.557, d14, None),
        (-66.968, 0.5, (1.51633, 64.14)),  # 15
        (8.092, d16, None),
        (7.519, 1.8, (1.881, 40.14)),
        (13.057, 0.91, None),
        (-1774.722, 0.5, (1.64769, 33.79)),
        (7.343, 0.87, None),  # 20
        (12.136, 2.95, (1.53071, 55.69)),
        (-7.219, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.53, None),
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
