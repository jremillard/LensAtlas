"""US8339501B2/embodiment-1: zoom lens, 18 elements, 4.638 to 106.291 mm, f/2.9 to 5.4. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d17, d26, d30, d32
    1: (4.638, 2.9033, 41.6646, 0.5323, 30.5211, 3.0, 8.05, 7.9285, 0.903024),
    2: (22.0088, 3.62516, None, 24.369, 7.0845, 1.9555, 13.2546, 15.8567, 0.901098),
    3: (106.2908, 5.40231, None, 40.8201, 2.0424, 0.0, 33.92, 8.3061, 0.864939),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    9: (0.0, 1.92281e-04, -4.38768e-06, 6.19331e-08, -5.38323e-10, 1.99361e-12, 0.0, 0.0),
    10: (0.0581002, 1.30724e-04, -3.47611e-07, -2.18393e-07, 8.34604e-09, -1.51391e-10, 0.0, 0.0),
    19: (0.0, -7.27276e-05, 2.36358e-07, 5.49604e-09, -4.41183e-10, -8.74528e-12, -1.14363e-13, 1.02006e-14),
}  # fmt: skip


def rows(d8, d16, d17, d26, d30, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (156.317, 1.25, (1.90366, 31.3)),  # 1
        (58.664, 0.01, (1.56732, 42.8)),
        (58.664, 4.105, (1.48749, 70.4)),
        (-372.718, 0.15, None),
        (59.139, 3.181, (1.497, 81.6)),  # 5
        (514.429, 0.15, None),
        (34.995, 3.431, (1.497, 81.6)),
        (95.594, d8, None),
        (5000.0, 1.2, (1.8047, 41)),
        (7.362, 4.637, None),  # 10
        (-21.172, 0.7, (1.7725, 49.6)),
        (25.975, 0.01, (1.56732, 42.8)),
        (25.975, 1.225, (1.94595, 18)),
        (72.482, 0.16, None),
        (20.668, 1.484, (1.92286, 20.9)),  # 15
        (87.788, d16, None),
        (0.0, d17, None),  # 17: stop
        (0.0, 1.2, None),
        (14.645, 1.772, (1.58332, 59.1)),
        (-54.553, 4.254, None),  # 20
        (20.589, 1.536, (1.60311, 60.7)),
        (-27.819, 0.01, (1.56732, 42.8)),
        (-27.819, 0.7, (1.8061, 33.3)),
        (14.188, 0.552, None),
        (119.994, 1.375, (1.497, 81.6)),  # 25
        (-17.321, d26, None),
        (20.411, 2.163, (1.60311, 60.7)),
        (-25.371, 0.01, (1.56732, 42.8)),
        (-25.371, 0.6, (1.71736, 29.5)),
        (-143.247, d30, None),  # 30
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d32, None),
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
