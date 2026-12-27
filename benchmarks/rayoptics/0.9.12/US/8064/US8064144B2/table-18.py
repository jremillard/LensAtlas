"""US8064144B2/table-18: zoom lens, 11 elements, 4.753 to 83.992 mm, f/2.92 to 5.12. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7526, 2.92199, 38.5613, 0.6, 30.6217, 6.6771, 5.0339, 0.876759),
    2: (33.0002, 3.34254, None, 24.7699, 4.0296, 4.5673, 11.1999, 0.867011),
    3: (83.9918, 5.12386, None, 29.6745, 2.4, 23.328, 2.2246, 0.845713),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.3339e-05, -1.61626e-06, 4.05408e-08, -7.54173e-10),
    15: (0.0, -3.37336e-04, -2.4126e-06, -4.80071e-07, 1.21221e-08),
    18: (0.0, -2.10927e-05, 1.48017e-06, -1.82833e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.06627, 1.3177, (1.84666, 23.8)),  # 1
        (31.48376, 4.9158, (1.497, 81.6)),
        (1728.23379, 0.15, None),
        (27.88601, 3.3597, (1.73057, 52.7)),
        (60.86419, d5, None),  # 5
        (39.64833, 0.7, (2.0006, 25.5)),
        (7.55348, 4.4, None),
        (-22.27615, 0.9883, (1.72949, 53)),
        (16.58189, 0.6721, None),
        (16.63263, 1.9486, (1.94595, 18)),  # 10
        (-137.62919, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (8.51724, 1.7945, (1.68197, 56.2)),
        (134.42539, 2.461, None),
        (10.64755, 2.0061, (1.67606, 53.7)),  # 15
        (-8.26781, 0.4533, (1.72936, 32.4)),
        (6.74795, d17, None),
        (12.89946, 2.5, (1.53888, 65.5)),
        (-15.41242, 0.45, (1.84541, 24.2)),
        (-29.55429, d20, None),  # 20
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d22, None),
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
