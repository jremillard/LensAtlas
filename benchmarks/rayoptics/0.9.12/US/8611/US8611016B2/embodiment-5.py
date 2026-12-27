"""US8611016B2/embodiment-5: zoom lens, 16 elements, 46.35 to 164.901 mm, f/4.12 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3504, 4.12011, 13.4481, 1.0, 5.4738, 28.6522, 8.2124, 9.4521, 17.091996),
    2: (82.4158, 5.25328, None, 15.3477, 5.1228, 14.6555, 9.5058, 8.1587, 17.091503),
    3: (164.9008, 5.76839, None, 30.7796, 3.3464, 1.0, 3.2294, 14.4352, 17.089506),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -9.65644e-06, -8.2071e-09),
    12: (0.0, 3.90372e-06, 1.18015e-08),
    17: (0.0, -2.08147e-05, 2.47893e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.2156, 1.0, (1.80518, 25.5)),  # 1
        (41.849, 4.8422, (1.497, 81.6)),
        (-451.3491, 0.15, None),
        (57.8536, 3.2484, (1.48749, 70.4)),
        (-1298.8882, d5, None),  # 5
        (481.122, 0.9, (1.8061, 33.3)),
        (15.6056, 2.186, (1.94595, 18)),
        (29.5361, d8, None),
        (-32.9128, 0.7, (1.62041, 60.3)),
        (255.1391, d10, None),  # 10
        (18.9846, 4.022, (1.7143, 38.9)),
        (-263.2516, 1.5, None),
        (0.0, 1.5274, None),  # 13: stop
        (107.1448, 0.8, (1.90366, 31.3)),
        (13.4281, 3.8488, (1.497, 81.6)),  # 15
        (292.3383, 6.9607, None),
        (23.3907, 3.8437, (1.5067, 70.5)),
        (-26.0011, 0.8, (1.80518, 25.5)),
        (-34.2835, d19, None),
        (20.5716, 0.6, (1.83481, 42.7)),  # 20
        (13.0579, 3.1108, None),
        (-28.4036, 0.6, (1.7725, 49.6)),
        (26.0589, 2.9432, (1.76182, 26.6)),
        (-32.8083, 0.15, None),
        (50.2477, 0.7685, (1.7725, 49.6)),  # 25
        (18.1686, d26, None),
        (17.31, 3.1831, (1.5168, 64.2)),
        (28.2837, d28, None),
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
