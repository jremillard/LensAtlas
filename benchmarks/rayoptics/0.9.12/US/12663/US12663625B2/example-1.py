"""US12663625B2/example-1: zoom lens, 17 elements, 24.72 to 130.99 mm, f/4.08 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d20, d25, d27, d30
    1: (24.72, 4.08, 37.84, 0.8, 21.36, 3.56, 5.67, 2.65, 22.48, 11.19),
    2: (71.0, 4.08, 16.95, 24.07, 5.5, 6.7, 2.53, 3.93, 21.2, 31.28),
    3: (130.99, 4.12, 9.38, 38.64, 2.38, 8.25, 0.98, 1.32, 23.81, 47.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 2.05926e-06, -6.49256e-09, 1.43475e-10, -8.63706e-13, 1.72787e-15),
    19: (0.0, 1.16892e-05, 2.31044e-09, 1.65677e-10, -1.0228e-12, 2.0751e-15),
    24: (0.0, -1.45679e-05, -5.25478e-09, 2.83437e-11, -1.22675e-12, 3.90918e-15),
    25: (0.0, 2.4347e-05, -7.8317e-09, 1.13711e-10, -1.3143e-12, 6.33455e-15),
}  # fmt: skip


def rows(d5, d12, d18, d20, d25, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.943, 1.2, (1.84666, 23.8)),  # 1
        (76.341, 5.41, (1.59522, 67.7)),
        (2763.932, 0.15, None),
        (65.022, 4.64, (1.59522, 67.7)),
        (417.392, d5, None),  # 5
        (120.904, 0.95, (1.883, 40.8)),
        (22.625, 5.85, None),
        (-65.433, 1.1, (1.59522, 67.7)),
        (25.859, 4.56, (1.85478, 24.8)),
        (-215.107, 1.0, None),  # 10
        (-50.639, 1.0, (1.76385, 48.5)),
        (333.33, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (45.875, 2.83, (2.00069, 25.5)),
        (8581.433, 2.87, None),  # 15
        (59.573, 0.95, (1.90366, 31.3)),
        (28.407, 4.74, (1.61772, 49.8)),
        (-104.849, d18, None),
        (-23.5, 0.7, (2.00069, 25.5)),
        (3399.386, d20, None),  # 20
        (24.526, 1.1, (1.77047, 29.7)),
        (19.682, 9.08, (1.53775, 74.7)),
        (-48.073, 0.15, None),
        (29.347, 5.32, (1.59522, 67.7)),
        (-67.001, d25, None),  # 25
        (67.84, 0.9, (1.72916, 54.7)),
        (25.927, d27, None),
        (-26.737, 0.9, (1.6134, 44.3)),
        (241.157, 4.41, (1.92286, 20.9)),
        (-60.028, d30, None),  # 30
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
