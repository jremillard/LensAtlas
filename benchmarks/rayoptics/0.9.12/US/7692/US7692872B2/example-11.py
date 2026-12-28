"""US7692872B2/example-11: zoom lens, 9 elements, 5.13 to 49.36 mm, f/3.2 to 6.03. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.13, 3.2, 40.79, 0.18, 15.82, 2.78, 3.92),
    2: (8.88, 4.12, 23.625, 3.37, 11.68, 7.64, 3.62),
    3: (15.73, 4.84, 13.53, 8.37, 8.42, 11.28, 3.81),
    4: (28.05, 5.46, 7.74, 12.9, 5.46, 14.36, 3.66),
    5: (49.36, 6.03, 4.465, 16.11, 1.81, 16.57, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.81732e-06, -1.87037e-09, -1.5532e-10, 9.02677e-13),
    4: (9.661, -3.9328e-05, -2.00203e-07, 3.14929e-08, -3.33174e-10),
    5: (0.42, 1.01051e-05, 4.74267e-06, -3.60845e-07, 1.07778e-08),
    8: (-2.31, -3.40789e-04, -1.41899e-06, 4.66531e-08, -4.58829e-09),
    10: (1.136, -8.36807e-04, -1.43011e-05, -2.79474e-06, 1.19726e-07),
    11: (-2.974, 4.74908e-04, 2.49079e-05, -4.47656e-06, 5.01551e-07),
    15: (0.0, 6.9323e-05, -4.75813e-06, 0.0, 0.0),
    16: (0.0, 1.85197e-04, -6.73714e-06, 3.90176e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.015, 0.8, (2.0017, 20.64)),  # 1
        (16.974, 3.62, (1.7725, 49.6)),
        (-253.655, d3, None),
        (-243.002, 0.8, (1.83481, 42.71)),
        (7.12, 2.31, None),  # 5
        (544.958, 2.28, (1.92286, 20.88)),
        (-11.937, 0.8, (1.83481, 42.71)),
        (41.477, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (6.151, 2.4, (1.83215, 52.64)),  # 10
        (-35.853, 0.11, None),
        (5.789, 1.46, (1.497, 81.54)),
        (56.461, 0.72, (2.0033, 28.27)),
        (3.69, d14, None),
        (36.03, 3.21, (1.76802, 49.24)),  # 15
        (-13.321, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 20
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
