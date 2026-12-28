"""US11768361B2/example-4: zoom lens, 21 elements, 24.74 to 269.98 mm, f/4.5 to 7.1. RayOptics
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
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d30, d33, d36
    1: (24.74, 4.5, 38.67, 0.85, 22.69, 15.27, 6.77, 8.13, 13.5),
    2: (79.99, 5.6, 15.14, 33.41, 10.6, 5.24, 3.26, 13.4, 47.65),
    3: (269.98, 7.1, 4.58, 80.4, 3.0, 1.03, 1.6, 18.19, 65.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (0.0, -1.08436e-05, 4.17684e-09, 1.56372e-10, -1.3702e-12, 3.08084e-15),
    27: (0.0, 1.71699e-05, -8.18445e-09, 1.2355e-10, -1.04479e-12, 2.33114e-15),
}  # fmt: skip


def rows(d5, d14, d25, d30, d33, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (159.83, 1.9, (1.95375, 32.3)),  # 1
        (94.73, 7.83, (1.497, 81.5)),
        (-269.099, 0.15, None),
        (72.354, 4.93, (1.497, 81.5)),
        (175.838, d5, None),  # 5
        (184.18, 1.25, (1.883, 40.8)),
        (22.733, 4.72, None),
        (-114.801, 1.15, (1.816, 46.6)),
        (32.066, 3.03, (1.89286, 20.4)),
        (53.73, 0.2, None),  # 10
        (36.255, 3.71, (1.85896, 22.7)),
        (-134.742, 2.72, None),
        (-35.468, 1.05, (1.883, 40.8)),
        (2278.179, d14, None),
        (0.0, 0.21, None),  # 15: stop
        (57.181, 3.06, (1.83481, 42.7)),
        (-57.747, 0.15, None),
        (41.068, 4.15, (1.497, 81.5)),
        (-31.694, 1.78, (2.00069, 25.5)),
        (-106.535, 1.28, None),  # 20
        (333.024, 1.33, (2.00069, 25.5)),
        (53.972, 2.2, None),
        (-36.939, 0.8, (1.53775, 74.7)),
        (51.235, 2.66, (2.00069, 25.5)),
        (-267.988, d25, None),  # 25
        (35.662, 6.3, (1.59522, 67.7)),
        (-37.172, 0.84, None),
        (-241.941, 1.0, (2.001, 29.1)),
        (41.065, 8.38, (1.48749, 70.2)),
        (-27.647, d30, None),  # 30
        (47.747, 2.6, (1.85896, 22.7)),
        (235.002, 0.9, (1.91082, 35.3)),
        (28.115, d33, None),
        (-39.766, 1.0, (1.95375, 32.3)),
        (36.123, 5.55, (1.85896, 22.7)),  # 35
        (-73.0, d36, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
