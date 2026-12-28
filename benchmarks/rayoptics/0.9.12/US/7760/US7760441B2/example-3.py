"""US7760441B2/example-3: zoom lens, 8 elements, 6.45 to 30.99 mm, f/3.8 to 5.71. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.45, 3.8, 32.35, 0.39, 10.12, 4.14, 3.88),
    2: (9.44, 4.65, 23.01, 1.3, 7.32, 8.02, 3.59),
    3: (13.88, 4.84, 15.27, 5.5, 5.28, 8.51, 4.18),
    4: (20.73, 5.34, 10.33, 8.66, 3.72, 11.02, 3.44),
    5: (30.99, 5.71, 7.02, 11.15, 1.4, 12.66, 3.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-15.332, -1.88932e-06, 1.7031e-07, -2.61058e-09, 2.32345e-11),
    4: (-38.248, 5.19477e-04, -7.34006e-06, 1.90845e-08, 1.82324e-10),
    5: (1.559, 7.231e-04, 7.91893e-06, 3.94183e-08, -2.48833e-10),
    10: (-2.245, 4.5766e-03, 5.9772e-05, -2.12712e-09, 1.45359e-11),
    11: (-35.219, 2.68117e-03, -4.9547e-05, -3.64104e-09, 2.57477e-11),
    13: (0.239, -5.63287e-03, 1.48575e-05, -1.10759e-09, 1.06832e-10),
    14: (-12.385, 4.09059e-04, -1.6153e-06, 3.70838e-08, 4.60643e-11),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.036, 0.7, (1.84666, 23.78)),  # 1
        (14.064, 3.33, (1.58313, 59.38)),
        (-45.329, d3, None),
        (-18.628, 0.7, (1.52542, 55.78)),
        (9.064, 2.18, None),  # 5
        (-11.292, 0.55, (1.741, 52.64)),
        (22.629, 1.26, (1.92286, 18.9)),
        (-103.658, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (3.621, 1.9, (1.58313, 59.38)),  # 10
        (-12.057, 0.39, None),
        (9.689, 0.6, (1.60687, 27.03)),
        (2.733, d13, None),
        (18.299, 2.3, (1.58313, 59.38)),
        (-21.127, d15, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.59, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
