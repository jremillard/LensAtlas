"""US9195032B2/example-4: zoom lens, 9 elements, 4.69 to 18.02 mm, f/2.04 to 4.77. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.69, 2.04, 41.56, 18.14, 4.15, 2.83, 1.81),
    2: (9.11, 3.22, None, 9.98, 2.59, 13.28, 1.07),
    3: (18.02, 4.77, None, 1.1, 4.42, 20.91, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.91111e-05, 9.83567e-08, -8.64103e-10, -3.48452e-12),
    2: (-0.58, -2.1666e-04, -1.3994e-07, -4.79094e-09, 0.0),
    8: (-0.463, -5.44461e-05, 2.29575e-07, 4.47084e-10, 0.0),
    9: (0.0, 2.24075e-04, -1.40874e-06, 8.48251e-09, 0.0),
    15: (0.0, 4.61499e-06, -5.50121e-08, 5.82837e-09, 0.0),
    17: (0.0, -1.13376e-04, 4.51512e-07, 3.26203e-08, 0.0),
    19: (0.0, 1.65047e-03, -4.18933e-05, 5.27429e-07, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.843, 0.7, (1.7432, 49.34)),  # 1
        (7.644, 2.33, None),
        (0.0, 9.9, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (24.51, 1.4, (1.92286, 18.9)),  # 5
        (51.949, d6, None),
        (0.0, 1.1, None),  # 7: stop
        (8.754, 2.45, (1.58313, 59.38)),
        (-28.998, 0.2, None),
        (9.476, 1.52, (1.51633, 64.14)),  # 10
        (11.791, 0.5, (1.84666, 23.78)),
        (6.561, 1.24, None),
        (55.251, 0.5, (1.69895, 30.13)),
        (13.166, 1.72, (1.58313, 59.38)),
        (-15.732, d15, None),  # 15
        (27.444, 0.5, (1.51633, 64.14)),
        (6.814, d17, None),
        (25.778, 2.49, (1.58313, 59.38)),
        (-9.413, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.39, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
