"""US12422652B2/embodiment-5: zoom lens, 28 elements, 15.5 to 125 mm, f/2.72 to 3.65. RayOptics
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
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d16, d23, d26
    1: (15.5, 2.72, 43.68, 1.15, 36.78, 15.6),
    2: (45.43, 2.72, 18.04, 32.05, 1.3, 20.18),
    3: (125.0, 3.65, 6.75, 47.32, 5.41, 0.8),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (3467510.0, -1.85081e-06, 8.6228e-07, -3.36003e-08, 2.48788e-09, -1.43335e-10, 6.95151e-12, -2.72926e-13, 8.28791e-15, -1.5348e-16, -1.43312e-19, 8.29901e-20, -1.84997e-21, 1.71165e-23, -5.76677e-26),
    8: (0.0625317, -3.17271e-07, 6.87046e-07, -2.266e-09, 1.43125e-10, -2.96547e-13, -5.94175e-13, 4.40694e-14, -1.43053e-15, 2.17723e-17, -1.27881e-19, 0.0, 0.0, 0.0, 0.0),
    17: (-20.5119, -3.0238e-07, 7.57415e-06, 1.1987e-07, -5.34569e-08, 1.34864e-08, -2.44195e-09, 2.61585e-10, -1.54366e-11, 4.59275e-13, -5.17011e-15, 0.0, 0.0, 0.0, 0.0),
    28: (-0.548566, -5.74786e-07, -2.15123e-06, 3.37741e-07, -1.22194e-07, 2.38781e-08, -2.95187e-09, 2.43059e-10, -1.28067e-11, 3.50023e-13, 1.70021e-15, -4.93893e-16, 1.75859e-17, -3.12553e-19, 2.66443e-21),
}  # fmt: skip


def rows(d16, d23, d26):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-92919.747, 2.8, (1.7936, 37.1)),  # 1
        (46.213, 31.28, None),
        (-80.185, 2.2, (1.64, 60.1)),
        (405.904, 0.15, None),
        (173.393, 9.6, (1.95906, 17.5)),  # 5
        (-773.241, 1.13, None),
        (172.093, 19.91, (1.497, 81.5)),
        (-78.558, 10.0, None),
        (123.276, 14.37, (1.48749, 70.2)),
        (-95.93, 2.1, (1.84666, 23.8)),  # 10
        (-619.664, 0.2, None),
        (206.684, 2.1, (1.834, 37.2)),
        (60.426, 19.56, (1.497, 81.5)),
        (-122.636, 0.2, None),
        (104.587, 9.94, (1.76385, 48.5)),  # 15
        (-280.164, d16, None),
        (92.902, 1.25, (2.001, 29.1)),
        (24.609, 9.48, None),
        (-31.994, 0.9, (1.59522, 67.7)),
        (36.193, 8.16, (1.85478, 24.8)),  # 20
        (-48.866, 2.99, None),
        (-24.869, 0.9, (1.83481, 42.7)),
        (-48.33, d23, None),
        (-40.414, 0.9, (1.603, 65.4)),
        (110.404, 3.63, (1.85478, 24.8)),  # 25
        (-14128.833, d26, None),
        (0.0, 0.5, None),  # 27: stop
        (54.485, 9.23, (1.90525, 35)),
        (-154.589, 0.2, None),
        (100.561, 1.2, (1.95375, 32.3)),  # 30
        (52.02, 5.42, (1.618, 63.3)),
        (182.937, 1.5, None),
        (187.161, 1.2, (2.001, 29.1)),
        (43.575, 8.14, (1.497, 81.5)),
        (-67.084, 0.2, None),  # 35
        (481.309, 5.4, (1.51633, 64.1)),
        (-45.307, 1.1, (1.83481, 42.7)),
        (-493.901, 41.51, None),
        (64.427, 8.29, (1.43875, 94.7)),
        (-48.192, 4.2, None),  # 40
        (114.073, 7.27, (1.8081, 22.8)),
        (-35.273, 1.1, (2.001, 29.1)),
        (143.661, 1.0, None),
        (108.863, 8.74, (1.51742, 52.4)),
        (-24.659, 1.2, (1.8919, 37.1)),  # 45
        (57.755, 0.2, None),
        (37.405, 11.11, (1.48749, 70.2)),
        (-58.875, 42.94, None),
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
