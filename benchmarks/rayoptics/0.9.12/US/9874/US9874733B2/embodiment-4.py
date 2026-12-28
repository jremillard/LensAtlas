"""US9874733B2/embodiment-4: zoom lens, 12 elements, 18.61 to 53.35 mm, f/3.54 to 5.87. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d8, d10, d16, d19, d23
    1: (18.61, 3.54, 36.28, 33.54, 4.71, 2.59, 2.6, 7.41, 35.08),
    2: (34.0, 4.56, 21.89, 10.75, 6.18, 1.12, 5.71, 4.3, 50.24),
    3: (53.35, 5.87, 14.36, 1.0, 6.87, 0.43, 8.45, 1.56, 69.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.362521, -1.47093e-05, 5.69429e-07, -6.5244e-09, 2.63608e-11, -3.21282e-14),
    4: (0.320136, -9.49699e-05, 2.15185e-06, -3.05065e-08, 1.73315e-10, -3.77321e-13),
    5: (0.0, -6.25809e-05, 1.83044e-06, -2.54929e-08, 1.59705e-10, -3.50033e-13),
    6: (0.0, -3.42857e-05, 6.55764e-07, -1.01352e-08, 7.10426e-11, -1.53571e-13),
    21: (0.0, 3.18801e-05, 1.14735e-07, -2.21204e-09, 3.68005e-11, -1.9968e-13),
}  # fmt: skip


def rows(d6, d8, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.63, 1.2, (1.60311, 60.6)),  # 1
        (14.211, 7.85, None),
        (67.441, 1.8, (1.52996, 55.8)),
        (20.164, 1.47, None),
        (31.961, 3.56, (1.607, 27)),  # 5
        (554.791, d6, None),
        (39.378, 2.17, (1.48749, 70.2)),
        (-68.407, d8, None),
        (-27.462, 0.6, (1.65844, 50.9)),
        (192.247, d10, None),  # 10
        (39.474, 3.05, (1.54115, 48.3)),
        (-34.003, 0.52, None),
        (32.852, 3.4, (1.48749, 70.2)),
        (-27.367, 0.6, (1.84666, 23.8)),
        (-71.484, 1.0, None),  # 15
        (0.0, d16, None),  # 16: stop
        (-144.634, 0.6, (1.6398, 34.5)),
        (13.08, 2.42, (1.73249, 29.3)),
        (38.276, d19, None),
        (237.247, 1.7, (1.52996, 55.8)),  # 20
        (165.297, 0.3, None),
        (230.092, 1.96, (1.51633, 64.1)),
        (-41.805, d23, None),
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
