"""US11143852B2/embodiment-2: zoom lens, 20 elements, 28.809 to 193.984 mm, f/3.56 to 5.75.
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
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d27, d29, d35
    1: (28.8088, 3.5613, 38.9265, 1.1522, 22.1323, 2.4416, 5.3399, 1.2932, 12.8482, 15.657),
    2: (74.9934, 4.4997, None, 30.8984, 7.0681, 3.6056, 4.1757, 4.9795, 9.162, 29.1223),
    3: (193.9843, 5.7497, None, 55.1293, 1.6849, 7.1001, 0.6812, 8.951, 5.1904, 42.1273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.87003e-07, 2.06774e-09, -1.18068e-11, 2.04323e-14, 0.0),
    20: (1.7375, 4.27377e-05, 5.59066e-08, 5.4011e-10, -1.90435e-12, 1.76795e-14),
    23: (0.3977, -1.92166e-05, -8.94668e-09, 5.51734e-10, -5.49188e-12, 1.83133e-14),
    24: (0.0, 9.0605e-06, -2.84346e-08, 5.73029e-10, -4.9097e-12, 1.567e-14),
    28: (0.0, -2.00094e-05, 1.97916e-07, -1.3479e-09, 2.09962e-12, 2.13721e-14),
    29: (0.0, -1.78331e-05, 2.09037e-07, -1.29736e-09, 5.07192e-13, 3.57901e-14),
}  # fmt: skip


def rows(d5, d13, d19, d22, d27, d29, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.3109, 1.2, (1.85478, 24.8)),  # 1
        (76.0948, 7.1171, (1.497, 81.61)),
        (-1072.3665, 0.2, None),
        (66.0148, 5.56, (1.59349, 67)),
        (283.4193, d5, None),  # 5
        (131.1407, 0.15, (1.5146, 49.96)),
        (117.045, 1.1, (1.90366, 31.31)),
        (22.8085, 5.5879, None),
        (-107.5361, 0.8, (1.83481, 42.72)),
        (24.097, 5.5879, (1.84666, 23.78)),  # 10
        (-64.4752, 0.6867, None),
        (-39.5818, 0.9, (1.8042, 46.5)),
        (-185.3667, d13, None),
        (0.0, 1.2, None),  # 14: stop
        (33.8846, 3.2667, (1.8, 29.84)),  # 15
        (-332.6257, 0.2, None),
        (5000.0, 3.7611, (1.57501, 41.5)),
        (-24.4679, 0.9, (1.834, 37.21)),
        (-43.8545, d19, None),
        (-22.9591, 0.15, (1.5146, 49.96)),  # 20
        (-26.0428, 0.8, (1.8707, 40.73)),
        (53.6491, d22, None),
        (28.6779, 4.6565, (1.6935, 53.18)),
        (-36.5598, 0.2, None),
        (34.5392, 0.8, (1.92119, 23.96)),  # 25
        (19.3565, 7.5164, (1.497, 81.61)),
        (-48.5874, d27, None),
        (57.6247, 0.9, (1.68893, 31.16)),
        (25.8168, d29, None),
        (40.1744, 9.5, (1.64769, 33.79)),  # 30
        (-25.7354, 0.2, None),
        (-28.7174, 0.9, (1.8707, 40.73)),
        (120.199, 5.7951, None),
        (-16.0, 1.0, (1.72916, 54.67)),
        (-26.9906, d35, None),  # 35
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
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
