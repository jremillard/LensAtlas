"""US9557542B2/example-4: zoom lens, 12 elements, 14.63 to 100.97 mm, f/4.55 to 6.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (14.63, 4.55, 41.836, 0.5, 24.55, 2.0, 22.35),
    2: (23.41, 5.44, None, 1.46, 13.76, 5.56, 24.3),
    3: (38.05, 5.36, None, 11.32, 7.68, 11.5, 16.66),
    4: (61.46, 5.52, None, 18.9, 3.98, 12.38, 16.8),
    5: (100.97, 6.42, None, 23.56, 1.52, 7.04, 29.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.47793e-04, 1.08021e-06, 7.44511e-09, -8.50234e-11),
    10: (0.0, -1.39618e-04, 1.47173e-06, 2.74729e-09, -5.56801e-11),
    16: (-0.234, -4.3904e-05, 1.99715e-07, 1.3706e-09, 0.0),
    17: (0.0, 8.90177e-05, 4.69065e-08, 0.0, 0.0),
    23: (0.0, 4.7684e-05, 1.55434e-07, 2.90532e-09, 0.0),
    24: (0.0, 2e-05, -2e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.0, 1.2, (2.00069, 25.46)),  # 1
        (34.022, 0.3, None),
        (35.477, 3.76, (1.72916, 54.68)),
        (149.743, 0.1, None),
        (28.699, 3.64, (1.72916, 54.68)),  # 5
        (97.637, d6, None),
        (41.795, 0.9, (2.0033, 28.27)),
        (10.247, 5.26, None),
        (-22.715, 0.8, (1.85135, 40.1)),
        (198.558, 0.11, None),  # 10
        (31.9, 2.83, (1.94595, 17.98)),
        (-27.035, 0.6, None),
        (-19.811, 0.8, (1.883, 40.76)),
        (-128.044, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (10.46, 2.6, (1.58313, 59.38)),
        (-37.577, 2.27, None),
        (48.553, 0.8, (1.91082, 35.25)),
        (7.732, 3.82, (1.497, 81.61)),
        (-18.209, d20, None),  # 20
        (-59.599, 0.8, (1.497, 81.61)),
        (12.676, 1.3, None),
        (18.368, 1.8, (1.52542, 55.78)),
        (58.363, d24, None),
        (0.0, 2.66, (1.51633, 64.14)),  # 25
        (0.0, 1.0, None),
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
