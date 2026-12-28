"""US7885013B2/example-9: zoom lens, 9 elements, 5.11 to 49.04 mm, f/3.35 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.11, 3.35, 40.525, 0.24, 15.5, 3.6, 4.03),
    2: (8.76, 4.3, 23.83, 3.7, 11.75, 8.64, 3.43),
    3: (15.96, 5.16, 13.335, 8.89, 8.65, 12.99, 3.11),
    4: (28.39, 5.72, 7.63, 13.71, 5.56, 15.5, 3.16),
    5: (49.04, 6.0, 4.48, 17.14, 1.48, 16.66, 3.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.12229e-06, 9.11239e-09, -2.77095e-10, 1.37494e-12),
    4: (0.0, -1.91222e-05, -8.95933e-07, 3.48869e-08, -3.07714e-10),
    5: (0.0, 1.45289e-04, 1.20898e-05, -5.45063e-07, 5.13417e-09),
    8: (0.0, -2.92513e-04, -2.92168e-06, 1.95347e-07, -4.0286e-09),
    10: (0.0, -5.66147e-04, -5.92936e-06, -1.97982e-06, 1.47438e-07),
    11: (0.0, 3.01744e-04, 4.10563e-06, -3.6496e-06, 3.09816e-07),
    15: (0.0, 4.35091e-05, -2.12004e-06, 0.0, 0.0),
    16: (0.0, 5.32277e-05, -4.48825e-06, 4.8377e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.824, 0.8, (1.94595, 17.98)),  # 1
        (19.346, 3.57, (1.76802, 49.24)),
        (-154.401, d3, None),
        (-128.26, 0.8, (1.85135, 40.1)),
        (6.303, 2.5, None),  # 5
        (-279.38, 0.7, (1.72916, 54.68)),
        (18.472, 1.06, (2.10225, 16.79)),
        (76.616, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.755, 2.38, (1.6935, 53.21)),  # 10
        (-18.998, 0.1, None),
        (5.34, 1.46, (1.497, 81.54)),
        (22.667, 0.51, (2.0033, 28.27)),
        (3.587, d14, None),
        (22.674, 2.63, (1.76802, 49.24)),  # 15
        (-20.422, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
