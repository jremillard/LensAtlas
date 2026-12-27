"""US8004585B2/embodiment-14: zoom lens, 19 elements, 12.361 to 58.206 mm, f/3.59 to 5.65.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d23, d31
    1: (12.3606, 3.59003, 44.6462, 0.4179, 14.8605, 2.9824, 6.851, 14.968672),
    2: (26.8091, 4.95559, None, 12.1408, 6.0603, 3.9321, 3.1106, 27.744334),
    3: (58.2061, 5.65473, None, 25.2691, 1.3629, 4.3321, 2.0, 41.075348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (5.57201, -3.5637e-05, -3.74234e-07, -1.39332e-08, 3.28664e-10, -4.83633e-12),
    15: (0.0, 1.15577e-05, -5.20999e-07, 1.1976e-07, 1.70358e-10, 0.0),
    16: (0.0, 4.94436e-05, -4.81411e-07, 1.04384e-07, 6.85884e-10, 0.0),
    24: (0.0, 8.79077e-06, -1.74664e-06, 4.96314e-08, -8.19694e-10, 2.72586e-12),
    25: (2.19312, 6.16469e-05, -8.57834e-07, 2.53752e-08, -3.86943e-10, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d23, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (43.6747, 0.01, (1.56732, 42.8)),
        (43.6747, 4.4158, (1.62299, 58.1)),
        (314.9689, 0.15, None),
        (39.8594, 3.9998, (1.58913, 61.3)),  # 5
        (199.87, d6, None),
        (107.6653, 0.7, (1.883, 40.8)),
        (8.9187, 4.7787, None),
        (-28.6746, 0.6, (1.72916, 54.7)),
        (18.5587, 0.01, (1.56732, 42.8)),  # 10
        (18.5587, 1.385, (1.94595, 18)),
        (44.7372, 0.15, None),
        (22.5031, 1.8309, (1.684, 31.3)),
        (149.3133, d14, None),
        (31.6323, 1.9149, (1.60671, 57.4)),  # 15
        (-23.4076, d16, None),
        (0.0, 0.8, None),  # 17: stop
        (10.4268, 3.7059, (1.49434, 66.2)),
        (293.3333, 0.01, (1.56732, 42.8)),
        (293.3333, 0.6, (1.82093, 33.5)),  # 20
        (12.2448, 2.8685, None),
        (-60.3477, 0.7, (1.8042, 46.5)),
        (0.0, d23, None),
        (23.634, 3.8902, (1.606, 57.5)),
        (-22.4583, 0.15, None),  # 25
        (27.7233, 3.9919, (1.48749, 70.4)),
        (-21.0461, 0.01, (1.56732, 42.8)),
        (-21.0461, 0.7, (1.82852, 29.8)),
        (18.799, 3.5351, None),
        (29.9451, 2.5313, (1.84666, 23.8)),  # 30
        (-705.1699, d31, None),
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
