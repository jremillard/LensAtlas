"""US12627890B1/example-3: zoom lens, 20 elements, 28.85 to 82.43 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d29, d31, d33, d37, d38
    1: (28.85, 2.91, 36.865, 0.8, 14.53, 7.56, 4.01, 8.93, 6.61, 16.06, 0.030661),
    2: (44.49, 2.91, 25.935, 13.98, 7.97, 4.28, 3.51, 9.29, 14.71, 16.31, 0.065003),
    3: (82.43, 2.91, 14.705, 31.34, 1.54, 1.62, 2.0, 13.12, 24.53, 17.44, -0.048126),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -3.37403e-06, 1.34159e-07, -5.76794e-10, 1.69875e-12, -2.78409e-15, 2.50288e-18),
    9: (0.0, 1.32495e-07, 1.33192e-07, -3.97494e-10, 7.45e-13, 0.0, 0.0),
    16: (0.0, -3.72463e-06, -4.95192e-09, 6.66067e-12, -7.3361e-14, 0.0, 0.0),
    28: (0.0, -1.3475e-05, -1.49714e-09, 3.73049e-12, 0.0, 0.0, 0.0),
    29: (0.0, 9.49055e-06, -2.65133e-08, 4.74191e-11, -9.15363e-14, 0.0, 0.0),
    30: (0.0, 9.79273e-06, -3.24912e-08, -2.00254e-12, 0.0, 0.0, 0.0),
    31: (0.0, 1.21281e-05, -1.34261e-08, -7.76419e-11, -1.38819e-13, 0.0, 0.0),
    32: (0.0, 8.62995e-06, -2.94658e-09, 2.61361e-11, -6.68665e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d29, d31, d33, d37, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (144.124, 2.1, (1.89286, 20.4)),  # 1
        (95.804, 6.36, (1.59282, 68.6)),
        (596.173, 0.25, None),
        (62.029, 6.5, (1.72916, 54.7)),
        (167.873, d5, None),  # 5
        (58.181, 1.2, (1.72916, 54.7)),
        (19.806, 6.5, None),
        (9181.595, 1.0, (1.76802, 49.2)),
        (63.84, 2.48, None),
        (-151.243, 0.9, (1.618, 63.4)),  # 10
        (21.07, 4.02, (2.00069, 25.5)),
        (69.53, 6.0, None),
        (-22.629, 0.8, (1.6968, 55.5)),
        (-33.038, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (38.259, 3.49, (1.85135, 40.1)),
        (790.043, 0.2, None),
        (86.812, 4.07, (1.437, 95.1)),
        (-50.466, 0.95, (1.713, 53.9)),
        (606.989, d20, None),  # 20
        (0.0, -1.1, None),
        (33.678, 0.95, (2.001, 29.1)),
        (19.275, 8.11, (1.497, 81.6)),
        (-52.616, 0.2, None),
        (-80.255, 4.16, (1.437, 95.1)),  # 25
        (-23.563, 0.95, (1.8061, 33.3)),
        (102.831, 0.2, None),
        (40.014, 7.35, (1.85135, 40.1)),
        (-27.765, d29, None),
        (56.763, 0.95, (1.85135, 40.1)),  # 30
        (24.306, d31, None),
        (56.255, 2.07, (1.61875, 63.7)),
        (60.0, d33, None),
        (-112.572, 3.68, (1.92286, 18.9)),
        (-41.986, 2.8, None),  # 35
        (-32.414, 1.2, (1.61772, 49.8)),
        (-274.966, d37, None),
        (0.0, d38, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
