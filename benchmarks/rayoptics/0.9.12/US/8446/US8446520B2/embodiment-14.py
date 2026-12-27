"""US8446520B2/embodiment-14: zoom lens, 10 elements, 5.275 to 12.378 mm, f/2.08 to 2.81. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.275, 2.07998, 45.16, 20.5042, 7.0596, 4.3377, 4.7142, 0.891824),
    2: (8.0447, 2.40399, None, 8.5076, 5.9981, 6.123, 6.0515, 0.878038),
    3: (12.378, 2.80753, None, 1.5, 3.0, 7.5808, 8.9806, 0.89669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.28649, 4.25785e-04, -2.79189e-06, 2.37543e-08, -9.54904e-11, -1.07445e-15),
    5: (3.61159, -3.16565e-04, -9.25957e-06, 1.86987e-07, -1.6232e-08, -4.8045e-19),
    10: (0.0770809, -1.57049e-04, 3.10975e-06, -3.50418e-07, 1.0786e-08, 0.0),
    17: (0.0, 8.39459e-06, 8.89406e-06, -1.1845e-06, 6.69475e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.24, 1.7, (1.8047, 41)),  # 1
        (7.76, 4.309, None),
        (14.859, 1.8, (1.94595, 18)),
        (23.494, d4, None),
        (11.627, 1.52, (1.80359, 40.8)),  # 5
        (142.857, 0.005, (1.56732, 42.8)),
        (142.857, 0.5, (1.8061, 33.3)),
        (13.323, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (12.801, 3.0, (1.68863, 52.8)),  # 10
        (-36.794, 1.569, None),
        (10.372, 1.768, (1.83481, 42.7)),
        (-13.185, 0.005, (1.56732, 42.8)),
        (-13.185, 0.4, (1.7552, 27.5)),
        (6.104, d15, None),  # 15
        (18.919, 1.458, (1.60602, 57.4)),
        (-49.239, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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
