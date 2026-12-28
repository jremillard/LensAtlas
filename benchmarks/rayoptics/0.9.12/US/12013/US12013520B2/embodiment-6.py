"""US12013520B2/embodiment-6: zoom lens, 25 elements, 5.27 to 100.02 mm, f/1.8 to 3. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d22, d25, d28, d34
    1: (5.27, 1.8, 46.24, 0.65, 1.5, 43.54, 11.61, 44.65),
    2: (25.0, 1.8, 12.41, 38.89, 1.93, 3.55, 16.99, 40.58),
    3: (100.02, 3.0, 3.15, 51.69, 1.5, 3.27, 1.47, 44.01),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.0, 6.33705e-07, 4.97024e-10, -1.03935e-12, 1.10992e-15, -6.42704e-19, 1.88953e-22, -2.2241e-26),
    10: (0.848264, 1.13518e-06, 6.12675e-11, -1.62443e-13, 1.11718e-16, -1.56772e-19, 1.16015e-22, -3.13681e-26),
    18: (-1.99999, 1.12587e-05, -1.07974e-07, 1.59488e-09, -4.07812e-12, -1.78963e-13, 1.90633e-15, -5.69855e-18),
    30: (-2.0, -5.24609e-06, 2.45713e-09, -3.06141e-12, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d22, d25, d28, d34):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (222.86, 2.7, (1.74951, 35.3)),  # 1
        (38.018, 23.41, None),
        (-164.951, 2.1, (1.788, 47.4)),
        (-510.499, 3.85, None),
        (-127.981, 2.1, (1.83481, 42.7)),  # 5
        (-611.588, 0.14, None),
        (90.447, 3.44, (1.92286, 18.9)),
        (137.588, 1.5, None),
        (92.743, 11.4, (1.497, 81.5)),
        (-123.308, 6.15, None),  # 10
        (112.229, 2.0, (1.8, 29.8)),
        (47.987, 17.88, (1.43875, 94.7)),
        (-181.493, 0.29, None),
        (692.803, 9.55, (1.43387, 95.1)),
        (-79.621, 0.29, None),  # 15
        (74.007, 8.1, (1.76385, 48.5)),
        (1028.446, d17, None),
        (767.895, 0.95, (2.001, 29.1)),
        (16.608, 3.9, None),
        (-221.905, 7.25, (1.84666, 23.8)),  # 20
        (-12.49, 0.7, (1.883, 40.8)),
        (55.149, d22, None),
        (32.298, 4.11, (1.6727, 32.1)),
        (-64.841, 0.8, (1.883, 40.8)),
        (1117.69, d25, None),  # 25
        (-30.301, 0.8, (1.72916, 54.7)),
        (54.234, 2.69, (1.84666, 23.8)),
        (-435.016, d28, None),
        (0.0, 1.0, None),  # 29: stop
        (113.765, 6.81, (1.603, 65.4)),  # 30
        (-38.646, 0.19, None),
        (30.343, 6.37, (1.57501, 41.5)),
        (-2440.118, 1.0, (1.95375, 32.3)),
        (46.651, d34, None),
        (-345.399, 3.55, (1.74077, 27.8)),  # 35
        (-52.589, 2.35, None),
        (94.149, 0.9, (1.883, 40.8)),
        (23.833, 4.75, (1.53996, 59.5)),
        (83.541, 0.19, None),
        (32.137, 9.01, (1.43875, 94.7)),  # 40
        (-27.579, 0.9, (2.001, 29.1)),
        (-112.02, 0.19, None),
        (59.016, 5.66, (1.48749, 70.2)),
        (-45.204, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),  # 45
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.41, None),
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
