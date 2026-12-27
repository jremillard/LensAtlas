"""US9134517B2/example-6: zoom lens, 13 elements, 12.62 to 100.95 mm, f/3.93 to 6.52. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d20, d24
    1: (12.62, 3.93, 45.77, 0.5, 26.45, 3.5, 3.0),
    2: (35.14, 5.89, None, 12.28, 9.59, 8.17, 15.01),
    3: (100.95, 6.52, None, 37.07, 1.5, 11.07, 15.8),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.153, -2.10594e-05, -2.68527e-07, 3.31699e-10),
    10: (0.0, -4.55193e-05, -2.8031e-07, 7.62992e-10),
    16: (-1.195, 2.63742e-05, 2.92325e-07, 5.80409e-10),
    17: (0.0, 6.9183e-05, 7.25599e-08, 3.6852e-10),
    23: (0.0, -2.50218e-05, 1.97337e-07, 2.7125e-09),
}  # fmt: skip


def rows(d6, d14, d20, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.0, 2.1, (1.80518, 25.42)),  # 1
        (45.071, 0.2, None),
        (45.614, 5.1, (1.497, 81.61)),
        (271.987, 0.15, None),
        (43.289, 3.91, (1.64, 60.08)),  # 5
        (159.86, d6, None),
        (98.029, 0.9, (1.91082, 35.25)),
        (11.33, 6.12, None),
        (-27.731, 1.0, (1.85135, 40.1)),
        (-151.182, 0.5, None),  # 10
        (80.927, 2.64, (1.94595, 17.98)),
        (-40.912, 1.47, None),
        (-18.168, 0.9, (1.816, 46.62)),
        (-33.48, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (13.06, 3.2, (1.58313, 59.38)),
        (-36.965, 3.8, None),
        (39.969, 0.9, (1.90366, 31.32)),
        (8.912, 3.8, (1.51823, 58.9)),
        (-20.173, d20, None),  # 20
        (-157.178, 1.0, (1.6968, 55.53)),
        (19.408, 1.5, None),
        (91.034, 1.12, (1.52542, 55.78)),
        (26.894, d24, None),
        (179.631, 4.74, (1.497, 81.61)),  # 25
        (-22.953, 12.84, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
