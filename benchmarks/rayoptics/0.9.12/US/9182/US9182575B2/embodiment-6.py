"""US9182575B2/embodiment-6: zoom lens, 8 elements, 4.553 to 21.581 mm, f/2.89 to 6.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.5528, 2.89308, 41.8796, 13.1497, 3.3156, 3.4993, 0.815258),
    2: (10.2951, 4.73186, None, 4.0849, 10.566, 3.1773, 0.791993),
    3: (21.5805, 6.0856, None, 0.3, 23.8497, 2.6559, 0.741283),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.70236e-04, 1.57345e-05, -3.38808e-07, -1.66954e-09, 1.55183e-10, -1.58235e-12, 0.0),
    2: (-3.9026, 3.09719e-03, -1.5854e-04, 1.10039e-05, -4.56689e-07, 8.76183e-09, -1.02722e-11, -1.39663e-12),
    5: (0.0, -5.29795e-04, -1.86252e-05, -1.72108e-06, 2.29543e-07, 4.49667e-10, -1.70054e-09, 0.0),
    14: (0.0, 6.43797e-04, -1.59684e-04, 1.78702e-05, -1.01388e-06, 2.02058e-08, 0.0, 0.0),
    15: (0.0, 1.00911e-03, -1.8149e-04, 1.93687e-05, -1.05735e-06, 2.05281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (388.354, 0.3, (1.772, 50)),  # 1
        (5.007, 2.02, None),
        (8.818, 1.171, (1.99537, 20.7)),
        (14.8, d4, None),
        (4.764, 1.223, (1.80434, 40.8)),  # 5
        (20.425, 0.15, None),
        (6.321, 0.976, (1.72, 50.3)),
        (83.092, 0.01, (1.56732, 42.8)),
        (83.092, 0.3, (1.84666, 23.8)),
        (3.46, 0.798, None),  # 10
        (25.798, 0.558, (1.834, 37.3)),
        (-25.424, 0.448, None),
        (0.0, d13, None),  # 13: stop
        (30.817, 1.383, (1.51835, 70.3)),
        (-14.498, d15, None),  # 15
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d17, None),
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
