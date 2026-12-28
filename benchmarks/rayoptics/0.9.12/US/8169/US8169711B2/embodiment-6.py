"""US8169711B2/embodiment-6: zoom lens, 12 elements, 4.4 to 75.16 mm, f/2.5 to 6.09. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d24, d26, d28
    1: (4.4, 2.5, 38.39, 0.7, 34.9, 15.8, 2.09, 4.38, 8.07, 0.99596),
    2: (13.59, 4.42, 15.92, 26.13, 13.12, 6.33, 2.71, 9.36, 13.83, 1.007316),
    3: (150.0, 7.51, 1.48, 101.56, 1.49, 1.49, 19.52, 21.14, 10.53, 1.001797),
    4: (5.81, 2.98, 33.72, 4.61, 28.16, 12.3, 1.65, 7.01, 8.57, 1.00616),
    5: (33.76, 5.37, 6.55, 59.19, 4.13, 5.07, 6.85, 8.23, 21.02, 1.013195),
    6: (75.16, 6.09, 2.95, 86.41, 1.49, 3.62, 13.68, 10.78, 20.83, 0.998148),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.30931, 3.7064e-05, 2.68934e-08, -1.2239e-09),
    17: (57.6692, 3.67189e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (340.091, 1.7, (1.8061, 33.3)),  # 1
        (84.993, 4.0, (1.497, 81.5)),
        (-381.518, 0.2, None),
        (71.329, 3.2, (1.7725, 49.6)),
        (202.443, d5, None),  # 5
        (29.162, 1.0, (1.883, 40.8)),
        (9.781, 2.6, None),
        (21.139, 0.8, (1.883, 40.8)),
        (12.616, 3.5, None),
        (-32.545, 0.7, (1.883, 40.8)),  # 10
        (78.404, 0.2, None),
        (23.282, 2.2, (1.94595, 18)),
        (1165.084, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (0.0, d15, None),  # 15
        (10.449, 3.0, (1.58313, 59.4)),
        (-78.459, 2.21, None),
        (32.505, 0.7, (1.84666, 23.9)),
        (11.179, 0.7, None),
        (25.703, 2.0, (1.48749, 70.2)),  # 20
        (-22.67, 0.3, None),
        (0.0, d22, None),
        (16.271, 1.0, (1.48749, 70.2)),
        (10.044, d24, None),
        (13.957, 2.0, (1.48749, 70.2)),  # 25
        (38.035, d26, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d28, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
