"""US8576492B2/embodiment-4: zoom lens, 14 elements, 4.45 to 65.447 mm, f/3.44 to 6.14. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4497, 3.44057, 44.8465, 0.3, 17.5156, 2.9673, 3.4442, 0.48583),
    2: (17.0715, 4.93618, None, 11.8239, 5.7604, 9.6372, 2.6568, 0.516928),
    3: (65.4465, 6.13742, None, 23.0982, 0.8791, 11.7242, 5.0262, 0.456592),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -2.43832e-04, 3.09032e-05, -9.76061e-07, 9.97676e-09, 0.0, 0.0, 0.0),
    8: (0.0, -4.35886e-04, -1.88562e-05, 7.93244e-06, -5.17166e-07, 1.49341e-08, -2.91643e-12, -9.80475e-12),
    14: (0.0, -6.32762e-04, 7.96501e-07, -6.15899e-06, 7.67277e-07, -5.16774e-08, 0.0, 0.0),
    15: (0.0, 1.12134e-04, -1.00326e-05, -8.86762e-07, -4.22673e-10, -1.3889e-08, 0.0, 0.0),
    24: (0.0, -3.87357e-04, 3.77291e-05, -3.04711e-06, 1.13074e-07, -2.82329e-09, 0.0, 0.0),
    25: (0.0, -2.37072e-04, 2.09946e-05, -1.36284e-06, -7.22202e-09, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.1096, 0.75, (1.84666, 23.8)),  # 1
        (25.3526, 0.01, (1.56732, 42.8)),
        (25.3526, 2.7899, (1.497, 81.6)),
        (-642.1517, 0.15, None),
        (24.043, 1.8212, (1.618, 63.4)),  # 5
        (73.3563, d6, None),
        (77.5387, 0.3, (1.8047, 41)),
        (5.1233, 3.4669, None),
        (-8.1346, 0.3, (1.7725, 49.6)),
        (-131.3037, 0.3671, None),  # 10
        (31.3514, 1.0979, (1.94595, 18)),
        (-31.3514, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (5.9489, 2.0324, (1.58332, 59.1)),
        (-17.8073, 0.7, None),  # 15
        (9.2687, 1.3979, (1.5168, 64.2)),
        (-68.2166, 0.01, (1.56732, 42.8)),
        (-68.2166, 0.3, (1.90366, 31.3)),
        (4.9014, 0.3562, None),
        (8.2782, 1.2148, (1.5431, 56)),  # 20
        (-22.9551, d21, None),
        (86.7629, 0.3, (1.83481, 42.7)),
        (9.621, d23, None),
        (8.239, 2.3656, (1.5431, 56)),
        (-166.6667, 2.9725, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
