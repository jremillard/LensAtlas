"""US8446511B2/example-2: zoom lens, 12 elements, 14.279 to 40.649 mm, f/3.52 to 5.76. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d19, d22
    1: (14.27926, 3.521, 42.05, 1.05836, 26.03096, 9.89578, 1.41294, 13.18859),
    2: (24.22818, 3.6928, None, 12.42282, 4.86906, 13.84712, 1.11656, 19.38467),
    3: (40.64942, 5.7579, None, 16.86721, 3.51074, 1.52108, 2.23423, 27.4414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.5976e-07, -1.7971e-08, 8.0384e-11, 0.0),
    11: (0.0, -5.9689e-06, -4.7338e-08, -1.5467e-10, 1.1302e-12),
    14: (0.0, -4.8253e-05, -5.603e-08, -4.4899e-10, 0.0),
    15: (0.0, 8.5204e-05, -3.5979e-07, 8.8359e-10, 0.0),
    22: (0.0, -2.1364e-06, 1.0987e-07, 4.0071e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.3405, 1.5, (1.94595, 17.98)),  # 1
        (70.7392, 4.5, (1.6968, 55.53)),
        (-941.2812, d3, None),
        (2092.0128, 1.2, (1.83481, 42.71)),
        (15.9497, 6.3742, None),  # 5
        (-304.5423, 1.1, (1.6935, 53.2)),
        (37.4086, 0.8222, None),
        (26.1684, 3.5, (1.84666, 23.78)),
        (151.1493, d9, None),
        (0.0, d10, None),  # 10: stop
        (21.4719, 3.0, (1.76802, 49.24)),
        (-86.603, 1.0, (1.84666, 23.78)),
        (126.7776, 5.8273, None),
        (17.9813, 5.0, (1.497, 81.54)),
        (-19.2416, 0.2, None),  # 15
        (-156.68, 1.0, (1.8, 29.84)),
        (16.7907, 2.3, None),
        (31.1241, 2.0, (1.8061, 40.92)),
        (910.8764, d19, None),
        (63.7665, 1.0, (1.8061, 40.92)),  # 20
        (16.1697, 1.0, (1.67412, 20.1)),
        (25.673, d22, None),
        (0.0, 4.2, (1.51633, 64.14)),
        (0.0, 1.9845, None),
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
