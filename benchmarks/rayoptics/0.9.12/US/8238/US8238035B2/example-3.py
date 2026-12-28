"""US8238035B2/example-3: zoom lens, 15 elements, 14.3 to 146.9 mm, f/4.08 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d16, d21, d27
    1: (14.3, 4.08, 39.8, 0.516, 1.963, 13.677, 6.224, 5.716, 11.903),
    2: (45.9, 5.4, None, 25.224, 2.863, 7.457, 1.269, 2.403, 29.995),
    3: (146.9, 5.77, None, 47.998, 6.211, 1.312, 0.806, 1.187, 43.288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (18.1311, 3.2422e-05, -4.0541e-07, 3.7525e-09, -1.7137e-11, 3.2072e-14),
    8: (0.204, 9.2398e-06, -5.4202e-07, 4.4512e-09, -3.5394e-11, 0.0),
    17: (-0.5447, -1.539e-05, 9.4736e-08, 2.8325e-10, -3.1053e-11, 0.0),
    18: (-27.1957, -9.3004e-07, 2.7346e-07, -4.2851e-09, 5.8264e-11, -7.3895e-13),
    22: (0.2126, -1.1506e-05, 4.9249e-07, 8.127e-10, 2.7368e-11, 0.0),
    23: (-0.7278, 5.6357e-05, 5.9386e-07, -3.6693e-09, 1.5914e-10, -3.7147e-13),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.516, 2.1, (1.85026, 32.27)),  # 1
        (48.916, 0.2, None),
        (48.393, 7.407, (1.497, 81.54)),
        (-396.98, 0.15, None),
        (44.354, 4.563, (1.497, 81.54)),  # 5
        (124.506, d6, None),
        (126.154, 1.2, (1.80476, 40.87)),
        (12.367, 5.11, None),
        (-26.275, 0.9, (1.83481, 42.71)),
        (1342.002, 0.15, None),  # 10
        (27.248, 3.569, (1.80518, 25.42)),
        (-33.488, d12, None),
        (-16.594, 0.9, (1.788, 47.37)),
        (32.583, 1.908, (1.7552, 27.51)),
        (-119.383, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (18.595, 4.521, (1.58313, 59.38)),
        (-76.713, 0.15, None),
        (18.614, 3.194, (1.618, 63.33)),
        (-650.182, 0.9, (1.90366, 31.32)),  # 20
        (17.356, d21, None),
        (17.671, 8.23, (1.4965, 81.53)),
        (-19.3, 5.169, None),
        (-20.763, 2.334, (1.58144, 40.75)),
        (-13.525, 1.2, (1.883, 40.76)),  # 25
        (49.761, 3.135, (1.68893, 31.07)),
        (-39.408, d27, None),
        (0.0, 4.082, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
