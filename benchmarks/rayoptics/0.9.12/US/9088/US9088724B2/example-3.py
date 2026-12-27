"""US9088724B2/example-3: zoom lens, 12 elements, 4.44 to 84.77 mm, f/3.62 to 7.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d21, d23, d25
    1: (4.44, 3.62, 41.165, 0.3, 18.92, 3.1, 2.52, 3.28),
    2: (18.81, 6.05, None, 8.85, 6.64, 5.74, 8.36, 3.19),
    3: (84.77, 7.02, None, 20.35, 0.3, 5.24, 12.82, 3.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.87035e-05, -2.10391e-08, 5.48618e-13, 0.0),
    7: (0.0, 1.81191e-04, -1.66031e-06, 1.65462e-07, 0.0),
    14: (0.0, -4.11881e-04, 6.21513e-07, 1.02195e-07, -3.3827e-08),
    15: (0.0, 8.41667e-04, -1.83259e-21, 0.0, 0.0),
    25: (0.0, 4.96859e-04, -7.38374e-06, 8.49509e-08, -7.26513e-28),
}  # fmt: skip


def rows(d4, d12, d21, d23, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.295, 0.7, (1.94595, 17.98)),  # 1
        (15.851, 0.1, None),
        (15.851, 3.2, (1.497, 81.54)),
        (-71.909, d4, None),
        (-56.757, 0.3, (1.883, 40.76)),  # 5
        (6.602, 2.3, None),
        (-40.246, 0.4, (1.7432, 49.34)),
        (25.058, 0.1, None),
        (12.886, 1.5, (1.94595, 17.98)),
        (-547.191, 0.35, None),  # 10
        (-29.955, 0.3, (1.83481, 42.71)),
        (75.965, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (4.867, 1.6, (1.58313, 59.38)),
        (-27.904, 0.3, None),  # 15
        (17.068, 0.9, (1.61881, 63.85)),
        (2236.619, 0.0, None),
        (2236.619, 0.3, (1.91082, 35.25)),
        (4.074, 0.2, None),
        (4.719, 1.49, (1.58313, 59.38)),  # 20
        (-13.32, d21, None),
        (-2972.62, 0.4, (1.7432, 49.34)),
        (5.59, d23, None),
        (60.0, 2.2, (1.7432, 49.34)),
        (-9.5, d25, None),  # 25
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
