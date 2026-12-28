"""US12422652B2/embodiment-2: zoom lens, 29 elements, 15.65 to 135.01 mm, f/2.72 to 3.65. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33
    1: (15.65, 2.72, 43.4, 1.4, 35.74, 15.18, 9.36),
    2: (46.99, 2.71, 17.48, 35.29, 1.3, 18.87, 6.21),
    3: (135.01, 3.65, 6.26, 52.03, 3.63, 0.8, 5.2),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (4003080.0, -1.64166e-06, 7.13698e-07, -2.7917e-08, 2.27291e-09, -1.34591e-10, 6.70852e-12, -2.69292e-13, 8.24557e-15, -1.52847e-16, -1.34492e-19, 8.28073e-20, -1.85709e-21, 1.72194e-23, -5.75372e-26),
    8: (0.0802218, -2.46466e-07, 7.23021e-07, -1.41861e-09, 2.04129e-10, -7.93646e-12, -2.81197e-13, 3.74398e-14, -1.36597e-15, 2.19377e-17, -1.36816e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-62.9688, 3.12266e-07, 6.50455e-06, 3.50879e-08, -4.76913e-08, 1.35743e-08, -2.45525e-09, 2.55951e-10, -1.48055e-11, 4.36524e-13, -4.95311e-15, 0.0, 0.0, 0.0, 0.0),
    29: (0.0380324, -4.69498e-07, -2.71715e-06, 2.97582e-07, -1.13699e-07, 2.30589e-08, -2.91756e-09, 2.4284e-10, -1.28417e-11, 3.51459e-13, 1.7839e-15, -5.03975e-16, 1.78561e-17, -3.14802e-19, 2.71927e-21),
}  # fmt: skip


def rows(d18, d25, d28, d33):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-97517.603, 2.8, (1.7936, 37.1)),  # 1
        (47.565, 28.34, None),
        (-91.172, 2.2, (1.64, 60.1)),
        (231.205, 0.15, None),
        (159.057, 8.0, (1.95906, 17.5)),  # 5
        (-563.831, 1.13, None),
        (193.066, 13.74, (1.497, 81.5)),
        (-99.305, 7.09, None),
        (492.04, 9.42, (1.48749, 70.2)),
        (-138.765, 2.1, (1.84666, 23.8)),  # 10
        (-181.879, 0.2, None),
        (311.431, 2.1, (1.84666, 23.8)),
        (61.101, 16.86, (1.497, 81.5)),
        (-674.762, 0.2, None),
        (179.867, 8.46, (1.43875, 94.7)),  # 15
        (-264.733, 0.2, None),
        (140.768, 12.0, (1.76385, 48.5)),
        (-157.528, d18, None),
        (149.683, 1.25, (2.001, 29.1)),
        (25.187, 8.26, None),  # 20
        (-35.252, 0.9, (1.59522, 67.7)),
        (36.531, 5.98, (1.85478, 24.8)),
        (-47.432, 2.57, None),
        (-26.833, 0.9, (1.83481, 42.7)),
        (-52.895, d25, None),  # 25
        (-37.409, 0.9, (1.603, 65.4)),
        (84.844, 2.15, (1.85478, 24.8)),
        (595.765, d28, None),
        (56.893, 7.06, (1.90525, 35)),
        (-126.351, 0.2, None),  # 30
        (268.076, 1.2, (1.95375, 32.3)),
        (49.468, 6.24, (1.618, 63.3)),
        (558.749, d33, None),
        (0.0, 1.5, None),  # 34: stop
        (198.423, 1.77, (2.001, 29.1)),  # 35
        (60.471, 7.34, (1.497, 81.5)),
        (-60.09, 0.95, None),
        (98.79, 11.42, (1.51633, 64.1)),
        (-47.588, 1.38, (1.83481, 42.7)),
        (395.221, 39.57, None),  # 40
        (58.875, 10.7, (1.43875, 94.7)),
        (-48.447, 4.2, None),
        (162.348, 9.03, (1.8081, 22.8)),
        (-31.389, 1.1, (2.001, 29.1)),
        (377.292, 1.0, None),  # 45
        (227.074, 8.02, (1.51742, 52.4)),
        (-24.601, 1.2, (1.8919, 37.1)),
        (64.373, 0.19, None),
        (37.901, 11.05, (1.48749, 70.2)),
        (-58.875, 40.0, None),  # 50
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
