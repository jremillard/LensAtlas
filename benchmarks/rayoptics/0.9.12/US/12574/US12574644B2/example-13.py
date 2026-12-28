"""US12574644B2/example-13: zoom lens, 16 elements, 20.61 to 67.91 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d22, d26, d30
    1: (20.61, 4.12, 43.855, 0.8, 17.65, 7.91, 3.19, 4.83, 15.34),
    2: (35.1, 4.12, 31.53, 12.02, 9.03, 4.62, 2.3, 9.02, 25.03),
    3: (67.91, 4.12, 17.655, 33.4, 2.0, 2.01, 2.69, 11.24, 38.39),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.99165e-06, -2.37679e-08, 3.86666e-11, 0.0),
    7: (0.0, -1.16328e-06, -3.28239e-08, -6.30053e-11, 0.0),
    13: (0.0, -1.02247e-05, 6.37612e-08, 3.68381e-10, -1.71654e-13),
    14: (0.0, -3.32252e-06, 8.10131e-08, 5.22332e-10, 0.0),
    21: (0.0, -3.31923e-05, -1.8474e-08, 1.44535e-10, 0.0),
    22: (0.0, 1.69633e-05, -4.06098e-09, -1.66768e-10, 0.0),
    25: (0.0, 2.45643e-05, -8.69498e-08, -9.23112e-11, 0.0),
    26: (0.0, 2.60724e-05, -1.0388e-07, 4.222e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.37, 1.7, (1.94595, 18)),  # 1
        (55.751, 7.39, (1.64, 60.2)),
        (406.601, d3, None),
        (152.916, 1.3, (1.7725, 49.6)),
        (14.958, 7.84, None),  # 5
        (-132.021, 1.0, (1.77002, 49.4)),
        (36.856, 0.2, None),
        (29.493, 4.64, (1.77047, 29.7)),
        (-65.485, 1.41, None),
        (-30.699, 0.9, (1.497, 81.6)),  # 10
        (1260.631, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (27.26, 2.87, (1.6935, 53.2)),
        (70.183, d14, None),
        (25.777, 1.3, (1.8707, 40.7)),  # 15
        (13.5, 6.0, (1.59349, 67)),
        (216.196, 1.81, None),
        (143.475, 3.02, (1.59282, 68.6)),
        (-35.93, 0.9, (1.73037, 32.2)),
        (122.988, 1.82, None),  # 20
        (30.759, 6.2, (1.4971, 81.6)),
        (-19.698, d22, None),
        (-93.436, 2.17, (1.85478, 24.8)),
        (-34.291, 0.38, None),
        (-33.054, 1.0, (1.77002, 49.4)),  # 25
        (40.969, d26, None),
        (107.798, 3.35, (1.497, 81.6)),
        (-135.326, 5.63, None),
        (-28.271, 1.0, (1.64, 60.2)),
        (-55.581, d30, None),  # 30
        (0.0, 0.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
