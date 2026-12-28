"""US8699146B2/table-1: zoom lens, 8 elements, 4.68 to 46.76 mm, f/3.2 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d15, d17, d21
    1: (4.68, 3.2, 42.3, 0.45, 12.921, 3.1, 5.071, 0.594709),
    2: (16.0, 4.6, 13.6, 12.008, 3.482, 4.607, 9.84, 0.59813),
    3: (46.76, 6.0, 4.8, 23.205, 0.305, 15.856, 5.072, 0.61525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.522e-04, -1.515e-05, 7.945e-07, -9.8e-08),
    10: (0.0, -5.491e-04, 1.842e-05, -2.464e-06, 0.0),
    12: (-1.0, -3.178e-04, 9.672e-05, -3.627e-05, 0.0),
    13: (0.0, -1.225e-04, -4.261e-04, 1.945e-05, 0.0),
    14: (0.0, 8.374e-05, -9.096e-04, 1.042e-04, 0.0),
    15: (0.0, 1.321e-03, -7.138e-04, 1.304e-04, 0.0),
    16: (0.0, -6.743e-05, -8.734e-05, 4.743e-06, -9.597e-08),
    17: (0.0, -7.972e-05, -9.46e-05, 4.587e-06, -8.287e-08),
}  # fmt: skip


def rows(d4, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.944, 0.9, (1.84666, 23.8)),  # 1
        (16.417, 0.32, None),
        (17.549, 2.847, (1.618, 63.4)),
        (-539.84, d4, None),
        (138.111, 0.6, (1.883, 40.8)),  # 5
        (5.256, 1.94, None),
        (67.086, 0.5, (1.59201, 67)),
        (6.616, 0.05, None),
        (6.144, 2.299, (1.6355, 23.6)),
        (47.063, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (4.296, 2.5, (1.497, 81.6)),
        (-9.307, 0.1, None),
        (9.15, 1.0, (1.60641, 27.2)),
        (3.751, d15, None),  # 15
        (17.0, 1.45, (1.54358, 55.7)),
        (77.613, d17, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
