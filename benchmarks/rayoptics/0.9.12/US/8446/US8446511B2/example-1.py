"""US8446511B2/example-1: zoom lens, 12 elements, 14.281 to 40.651 mm, f/3.48 to 5.76. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d19, d22
    1: (14.28058, 3.4824, 40.85, 0.99972, 25.10689, 10.33688, 1.19364, 13.5075),
    2: (24.22973, 3.8174, None, 12.80797, 6.78556, 11.54172, 1.1879, 18.80782),
    3: (40.65127, 5.7579, None, 16.15066, 3.41673, 1.50036, 1.18619, 28.88126),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (1.0, 2.7466e-06, 3.4652e-09, -1.1234e-10),
    11: (0.0, -2.0116e-05, -1.6004e-07, 0.0),
    12: (0.0, -1.306e-05, -1.8591e-07, 4.2386e-10),
    15: (0.0, 7.3875e-05, 2.5574e-07, -1.2551e-09),
}  # fmt: skip


def rows(d3, d9, d10, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.971, 1.5, (1.92286, 18.9)),  # 1
        (49.4676, 3.7352, (1.804, 46.57)),
        (143.9824, d3, None),
        (90.1274, 1.5053, (1.84666, 23.78)),
        (13.8963, 7.4674, None),  # 5
        (-40.0282, 1.1523, (1.6935, 53.2)),
        (26.4226, 0.4177, None),
        (24.4014, 4.8612, (1.84666, 23.78)),
        (-79.3088, d9, None),
        (0.0, d10, None),  # 10: stop
        (18.0936, 2.7323, (1.8208, 42.71)),
        (165.5978, 4.2202, None),
        (22.9053, 1.3929, (1.84666, 23.78)),
        (10.6875, 4.1457, (1.497, 81.54)),
        (-83.1506, 0.1, None),  # 15
        (92.4799, 0.57, (1.8, 29.84)),
        (20.7081, 2.1302, None),
        (39.8829, 3.9655, (1.7859, 44.2)),
        (-62.6006, d19, None),
        (97.2996, 1.0, (1.83481, 42.71)),  # 20
        (21.3586, 1.0, (1.63547, 22.84)),
        (31.8237, d22, None),
        (0.0, 4.2, (1.51633, 64.14)),
        (0.0, 1.9766, None),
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
