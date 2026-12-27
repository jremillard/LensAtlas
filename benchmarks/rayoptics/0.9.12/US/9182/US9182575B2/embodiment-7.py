"""US9182575B2/embodiment-7: zoom lens, 8 elements, 4.521 to 21.585 mm, f/2.22 to 5.85. RayOptics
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
    1: (4.5209, 2.21864, 42.0205, 13.1497, 3.3156, 3.4993, 0.822968),
    2: (10.2608, 3.44045, None, 4.0849, 10.566, 3.1773, 0.801565),
    3: (21.585, 5.85342, None, 0.3, 23.8497, 2.6559, 0.794525),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.41328e-04, 1.77078e-05, -3.80834e-07, -1.9626e-09, 1.69558e-10, -1.70289e-12, 0.0),
    2: (-4.07113, 3.01642e-03, -1.53223e-04, 1.09812e-05, -4.52714e-07, 8.75368e-09, -1.94024e-11, -1.24676e-12),
    5: (0.0, -5.25358e-04, -2.4142e-05, -1.41858e-06, 2.33286e-07, -2.78033e-09, -1.46078e-09, 0.0),
    14: (0.0, 6.43797e-04, -1.59684e-04, 1.78702e-05, -1.01388e-06, 2.02058e-08, 0.0, 0.0),
    15: (0.0, 1.00911e-03, -1.8149e-04, 1.93687e-05, -1.05735e-06, 2.05281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (577.057, 0.1, (1.772, 50)),  # 1
        (5.175, 2.02, None),
        (8.864, 0.787, (1.99537, 20.7)),
        (14.431, d4, None),
        (4.718, 1.223, (1.80434, 40.8)),  # 5
        (21.378, 0.15, None),
        (6.211, 0.976, (1.72, 50.3)),
        (48.767, 0.01, (1.56732, 42.8)),
        (48.767, 0.3, (1.84666, 23.8)),
        (3.375, 0.798, None),  # 10
        (24.643, 0.558, (1.834, 37.3)),
        (-29.286, 0.448, None),
        (0.0, d13, None),  # 13: stop
        (25.291, 1.014, (1.51835, 70.3)),
        (-14.937, d15, None),  # 15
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
