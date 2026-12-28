"""US12422652B2/embodiment-3: zoom lens, 29 elements, 15.4 to 120 mm, f/2.72 to 3.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d34
    1: (15.4, 2.72, 43.86, 1.15, 39.95, 11.07, 10.3),
    2: (44.77, 2.71, 18.29, 37.22, 3.54, 16.19, 5.52),
    3: (120.0, 3.65, 7.03, 55.04, 5.01, -0.3, 2.72),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (-2.0, -1.81264e-06, 9.46087e-07, -2.33898e-08, 1.98046e-09, -1.25328e-10, 6.52397e-12, -2.69889e-13, 8.28901e-15, -1.52146e-16, -1.35643e-19, 8.26328e-20, -1.86398e-21, 1.72135e-23, -5.54763e-26),
    8: (-1.73472, 7.34189e-07, 1.56357e-07, 5.71705e-08, -4.81413e-09, 2.24211e-10, -4.53396e-12, -3.49507e-14, 2.15972e-15, 4.1842e-17, -1.64695e-18, -3.72718e-20, 1.73307e-21, -1.61616e-23, 0.0),
    19: (-2.00013, -1.29064e-06, 4.92053e-06, -9.34903e-08, -5.35701e-08, 1.78894e-08, -2.79944e-09, 2.53904e-10, -1.33097e-11, 3.63938e-13, -3.74615e-15, 0.0, 0.0, 0.0, 0.0),
    29: (6.86656, 3.56173e-07, -5.52331e-06, 2.12892e-07, -7.98772e-08, 1.783e-08, -2.64295e-09, 2.46522e-10, -1.35601e-11, 3.40292e-13, 3.3822e-15, -4.30457e-16, 1.09085e-17, -2.11316e-19, 3.66574e-21),
}  # fmt: skip


def rows(d18, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4757.03, 2.8, (1.801, 35)),  # 1
        (43.063, 27.48, None),
        (-75.597, 2.2, (1.63854, 55.4)),
        (279.965, 0.15, None),
        (163.987, 7.69, (1.95906, 17.5)),  # 5
        (-320.772, 1.13, None),
        (190.118, 13.03, (1.53775, 74.7)),
        (-98.84, 5.51, None),
        (401.642, 10.71, (1.48749, 70.2)),
        (-90.8, 2.1, (1.84666, 23.8)),  # 10
        (-171.934, 0.2, None),
        (182.75, 2.1, (1.80518, 25.4)),
        (57.726, 13.53, (1.43875, 94.7)),
        (-770.935, 0.2, None),
        (159.541, 6.0, (1.43387, 95.1)),  # 15
        (-453.397, 0.2, None),
        (185.323, 8.81, (1.76385, 48.5)),
        (-132.294, d18, None),
        (113.971, 1.25, (2.001, 29.1)),
        (24.186, 6.46, None),  # 20
        (-41.222, 0.9, (1.59522, 67.7)),
        (30.642, 6.03, (1.85478, 24.8)),
        (-62.383, 3.17, None),
        (-25.353, 0.9, (1.83481, 42.7)),
        (-44.36, d25, None),  # 25
        (-38.406, 0.9, (1.53775, 74.7)),
        (127.237, 2.68, (1.85478, 24.8)),
        (667.742, d28, None),
        (66.593, 6.13, (1.90525, 35)),
        (-64.439, 0.2, None),  # 30
        (-78.104, 1.2, (1.95375, 32.3)),
        (1444.439, 3.47, (1.618, 63.3)),
        (-154.076, 1.0, None),
        (0.0, d34, None),  # 34: stop
        (168.02, 1.8, (2.001, 29.1)),  # 35
        (49.624, 8.61, (1.497, 81.5)),
        (-58.231, 0.2, None),
        (88.195, 6.21, (1.51633, 64.1)),
        (-53.581, 2.0, (1.83481, 42.7)),
        (243.63, 41.99, None),  # 40
        (61.033, 9.38, (1.43875, 94.7)),
        (-50.126, 4.2, None),
        (255.432, 7.95, (1.8081, 22.8)),
        (-35.562, 1.1, (2.001, 29.1)),
        (-1466.352, 1.0, None),  # 45
        (161.235, 10.33, (1.51742, 52.4)),
        (-26.752, 1.2, (1.8919, 37.1)),
        (51.269, 0.72, None),
        (37.558, 10.15, (1.48749, 70.2)),
        (-58.875, 42.87, None),  # 50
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
