"""US9588324B2/example-15: zoom lens, 13 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d12, d20, d24
    1: (12.4, 1.8, 45.89, 0.5, 4.19, 8.74, 6.42, 0.5),
    2: (21.04, 2.2, None, 8.92, 3.95, 4.28, 4.16, 7.62),
    3: (35.71, 2.42, None, 12.72, 3.5, 0.85, 1.12, 20.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.82413e-06, -3.1804e-09, -2.89705e-11),
    5: (0.0, -3.38058e-06, 7.71621e-09, 0.0),
    11: (0.0, 2.94045e-05, 1.2939e-07, 0.0),
    14: (0.0, -1.09203e-05, 3.27818e-08, 2.32571e-12),
    15: (0.0, 3.25035e-05, -3.94221e-08, 0.0),
    19: (0.0, -1.88641e-05, -2.39225e-07, 0.0),
    20: (0.0, 1.01467e-04, -1.50773e-07, 3.16271e-09),
    24: (0.0, -3.20227e-05, 8.74368e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d12, d20, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.392, 1.2, (1.92286, 20.88)),  # 1
        (28.702, 6.51, (1.72916, 54.68)),
        (241.745, d3, None),
        (96.396, 0.7, (1.85135, 40.1)),
        (11.676, 4.42, None),  # 5
        (41.677, 0.7, (1.85135, 40.1)),
        (15.694, 2.45, (1.94595, 17.98)),
        (36.533, d8, None),
        (-68.807, 1.39, (1.92286, 20.88)),
        (-28.545, 0.94, None),  # 10
        (-16.0, 0.7, (1.85135, 40.1)),
        (-49.642, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (18.434, 6.67, (1.7432, 49.34)),
        (-39.884, 1.65, None),  # 15
        (27.347, 5.8, (1.61772, 49.81)),
        (-15.853, 0.7, (1.92286, 20.88)),
        (54.043, 2.48, None),
        (139.35, 4.5, (1.53071, 55.69)),
        (-18.042, d20, None),  # 20
        (-42.071, 3.39, (1.92286, 20.88)),
        (-20.169, 2.9, None),
        (-16.69, 0.8, (1.85135, 40.1)),
        (-319.86, d24, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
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
