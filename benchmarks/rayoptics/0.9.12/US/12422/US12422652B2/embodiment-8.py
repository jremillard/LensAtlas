"""US12422652B2/embodiment-8: zoom lens, 29 elements, 15.4 to 119.76 mm, f/2.72 to 3.65. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d18, d23, d25, d28, d33
    1: (15.4, 2.72, 43.86, 1.15, 3.28, 40.18, 10.59, 9.78),
    2: (45.0, 2.71, 18.21, 37.59, 3.09, 4.72, 14.36, 5.24),
    3: (119.76, 3.65, 7.04, 55.59, 3.53, 2.08, 1.23, 2.56),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (399787.0, -1.66838e-06, 1.03414e-06, -2.38278e-08, 1.93082e-09, -1.27098e-10, 6.60034e-12, -2.69268e-13, 8.26805e-15, -1.52572e-16, -1.38059e-19, 8.28003e-20, -1.86068e-21, 1.7192e-23, -5.618e-26),
    8: (-1.2059, -2.75867e-07, 6.04613e-07, -1.66535e-09, 1.30338e-10, -4.31108e-12, -2.1771e-13, 1.9818e-14, -6.40065e-16, 9.48792e-18, -5.65209e-20, 0.0, 0.0, 0.0, 0.0),
    19: (7.2108, -1.5294e-06, 4.55833e-06, -1.24957e-07, -5.1068e-08, 1.78561e-08, -2.79624e-09, 2.53114e-10, -1.33211e-11, 3.67957e-13, -3.83738e-15, 0.0, 0.0, 0.0, 0.0),
    29: (-0.17694, -3.61691e-07, -2.43116e-06, 2.8556e-07, -1.07245e-07, 2.23171e-08, -2.89273e-09, 2.43693e-10, -1.28573e-11, 3.47248e-13, 1.75278e-15, -4.89533e-16, 1.80412e-17, -3.61594e-19, 3.81973e-21),
}  # fmt: skip


def rows(d18, d23, d25, d28, d33):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31009.925, 2.8, (1.801, 35)),  # 1
        (43.248, 28.09, None),
        (-75.259, 2.2, (1.6516, 58.5)),
        (319.253, 0.15, None),
        (168.188, 8.84, (1.89286, 20.4)),  # 5
        (-235.321, 1.13, None),
        (154.953, 13.15, (1.53775, 74.7)),
        (-104.494, 6.03, None),
        (962.112, 7.69, (1.43875, 94.7)),
        (-112.855, 2.1, (1.85478, 24.8)),  # 10
        (-195.432, 0.2, None),
        (149.662, 2.1, (1.80518, 25.4)),
        (56.047, 15.24, (1.43875, 94.7)),
        (-595.811, 0.52, None),
        (189.224, 6.89, (1.43387, 95.1)),  # 15
        (-418.849, 0.2, None),
        (177.934, 8.7, (1.76385, 48.5)),
        (-146.341, d18, None),
        (118.284, 1.25, (2.001, 29.1)),
        (24.302, 6.57, None),  # 20
        (-38.096, 0.9, (1.59522, 67.7)),
        (32.271, 5.94, (1.85478, 24.8)),
        (-59.594, d23, None),
        (-24.804, 0.9, (1.83481, 42.7)),
        (-39.952, d25, None),  # 25
        (-36.316, 0.9, (1.603, 65.4)),
        (89.118, 2.11, (1.85478, 24.8)),
        (547.801, d28, None),
        (68.309, 6.83, (1.90525, 35)),
        (-112.002, 0.2, None),  # 30
        (-525.814, 1.2, (1.95375, 32.3)),
        (130.251, 3.66, (1.618, 63.3)),
        (-160.4, d33, None),
        (0.0, 1.8, None),  # 34: stop
        (177.658, 1.8, (2.001, 29.1)),  # 35
        (51.018, 11.07, (1.497, 81.5)),
        (-59.46, 0.2, None),
        (100.498, 9.14, (1.51633, 64.1)),
        (-50.019, 1.1, (1.83481, 42.7)),
        (674.822, 41.24, None),  # 40
        (64.337, 8.11, (1.43875, 94.7)),
        (-48.022, 2.73, None),
        (273.905, 8.8, (1.8081, 22.8)),
        (-35.243, 1.1, (2.001, 29.1)),
        (-1291.761, 0.71, None),  # 45
        (211.047, 8.98, (1.51742, 52.4)),
        (-26.335, 1.2, (1.8919, 37.1)),
        (52.567, 0.41, None),
        (37.385, 11.11, (1.48749, 70.2)),
        (-58.875, 42.99, None),  # 50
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
