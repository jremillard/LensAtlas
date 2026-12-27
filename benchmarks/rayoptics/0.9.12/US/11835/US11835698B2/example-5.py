"""US11835698B2/example-5: zoom lens, 13 elements, 28.84 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d19, d21, d25
    1: (28.84, 2.91, 32.65, 51.62, 8.53, 7.27, 2.66, 10.08, 14.84),
    2: (39.87, 2.91, None, 30.19, 10.73, 5.07, 1.59, 13.54, 20.01),
    3: (67.9, 2.91, None, 0.78, 14.84, 0.95, 3.99, 15.88, 28.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -1.03705e-04, 1.85435e-07, 3.55118e-10, -1.06687e-11, 3.80401e-14),
    23: (0.0, -9.10151e-05, 2.5048e-07, -4.8916e-10, -1.47203e-12, 7.39486e-15),
}  # fmt: skip


def rows(d4, d9, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-670.741, 1.75, (1.804, 46.6)),  # 1
        (37.1, 9.98, None),
        (57.526, 2.56, (1.98612, 16.5)),
        (80.942, d4, None),
        (55.761, 1.0, (1.68893, 31.1)),  # 5
        (31.691, 7.27, (1.72916, 54.7)),
        (-89.018, 0.12, None),
        (28.507, 1.87, (1.497, 81.5)),
        (32.548, d9, None),
        (-45.683, 1.0, (1.63636, 35.4)),  # 10
        (193.361, d11, None),
        (35.34, 5.48, (2.00069, 25.5)),
        (-236.182, 0.49, None),
        (0.0, 2.34, None),  # 14: stop
        (-104.119, 1.15, (1.85478, 24.8)),  # 15
        (19.312, 6.73, (1.497, 81.5)),
        (-66.325, 0.15, None),
        (42.684, 2.91, (1.72916, 54.7)),
        (-223.15, d19, None),
        (-64.63, 0.95, (1.60342, 38)),  # 20
        (35.092, d21, None),
        (-93.365, 2.3, (1.5311, 55.9)),
        (-10000.0, 0.15, None),
        (155.537, 3.0, (1.95906, 17.5)),
        (-135.592, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
