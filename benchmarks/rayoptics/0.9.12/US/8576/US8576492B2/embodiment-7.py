"""US8576492B2/embodiment-7: zoom lens, 9 elements, 4.657 to 22.051 mm, f/2.9 to 6.37. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.657, 2.90051, 41.9158, 14.8661, 3.4705, 1.0, 0.800423),
    2: (10.1335, 4.56685, None, 4.7519, 7.6218, 2.8138, 0.796853),
    3: (22.0509, 6.36731, None, 0.3, 22.5087, 1.0, 0.790505),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 5.36509e-06, -8.80525e-06, 2.78793e-07, -2.73007e-09, 0.0, 0.0, 0.0),
    2: (-0.79072, 1.73138e-04, -2.18061e-05, 1.60898e-06, -1.17064e-07, 5.04376e-09, -9.09651e-11, 3.70038e-13),
    5: (0.0, -2.13927e-04, -2.25575e-05, 7.30892e-06, -1.49209e-06, 1.43204e-07, -5.34905e-09, 0.0),
    17: (0.0, -2.79314e-04, 1.31652e-04, -1.4122e-05, 6.77625e-07, -1.21299e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (107.6193, 0.3, (1.8047, 41)),  # 1
        (4.8003, 2.2266, None),
        (9.2319, 1.3064, (2.0196, 21.5)),
        (17.0249, d4, None),
        (6.1571, 1.1082, (1.8047, 41)),  # 5
        (25.1425, 0.15, None),
        (4.8331, 1.8086, (1.497, 81.6)),
        (16.8091, 0.01, (1.56732, 42.8)),
        (16.8091, 0.3, (1.84666, 23.8)),
        (3.5781, 0.628, None),  # 10
        (13.954, 0.7, (1.83481, 42.7)),
        (-50.5907, 0.448, None),
        (0.0, d13, None),  # 13: stop
        (-81.1399, 0.7617, (1.487, 70.4)),
        (-34.0296, d15, None),  # 15
        (33.7682, 1.383, (1.51845, 70)),
        (-20.741, 2.0, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
