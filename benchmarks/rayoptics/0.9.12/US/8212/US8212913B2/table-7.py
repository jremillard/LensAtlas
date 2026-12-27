"""US8212913B2/table-7: zoom lens, 12 elements, 4.753 to 83.979 mm, f/2.92 to 5.04. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21
    1: (4.7527, 2.91865, 38.5658, 0.6, 29.4831, 6.5761, 4.8935),
    2: (33.0026, 3.30336, None, 24.4631, 3.3553, 3.4161, 11.287),
    3: (83.9794, 5.03762, None, 29.3748, 2.1, 23.0855, 2.0923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.47919e-04, -1.10265e-05, 1.53573e-07, -1.01357e-09),
    9: (0.0, 3.35472e-04, -1.13508e-05, 1.6425e-07, -9.04682e-10),
    16: (0.0, -3.01134e-04, -1.93372e-06, -3.62595e-07, 8.10901e-09),
    19: (0.0, -2.32545e-05, 1.43861e-06, -1.82598e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.62133, 1.15, (1.84666, 23.8)),  # 1
        (30.94094, 4.7458, (1.497, 81.6)),
        (2563.71125, 0.15, None),
        (27.26452, 3.084, (1.74676, 49.5)),
        (59.74032, d5, None),  # 5
        (31.36034, 0.7, (2.0006, 25.5)),
        (7.63968, 4.3993, None),
        (-19.60369, 0.8, (1.725, 54)),
        (21.36682, 1.154, None),
        (17.76074, 2.3189, (1.92286, 20.9)),  # 10
        (-29.7135, 0.45, (1.8053, 41.1)),
        (131.71172, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.93187, 1.7941, (1.68441, 56)),
        (215.91767, 2.5429, None),  # 15
        (10.91837, 2.0416, (1.66942, 46.6)),
        (-8.73541, 0.5235, (1.72812, 29.5)),
        (7.07039, d18, None),
        (13.4297, 3.1933, (1.57066, 61.6)),
        (-15.40937, 0.45, (1.847, 23.8)),  # 20
        (-32.10015, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, 0.87, None),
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
