"""US12627890B1/example-5: zoom lens, 20 elements, 23.7 to 67.9 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d29, d31, d33, d38
    1: (23.7, 2.91, 42.395, 0.8, 17.51, 7.96, 4.39, 6.3, 4.38, 0.035376),
    2: (41.27, 2.91, 27.66, 16.17, 7.19, 3.78, 3.36, 8.41, 15.41, 0.043146),
    3: (67.9, 2.91, 17.68, 30.38, 1.54, 1.6, 2.0, 13.71, 26.01, 0.017084),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 3.14565e-07, 3.99692e-09, -8.13208e-12, -6.7959e-15, 3.16336e-17, -2.23702e-20),
    7: (0.0, -1.637e-07, -2.9241e-09, 6.55114e-11, -1.75669e-13, 0.0, 0.0),
    16: (0.0, -3.13148e-06, -7.0774e-09, 1.58284e-11, -1.26483e-13, 0.0, 0.0),
    28: (0.0, -1.46353e-05, -1.7937e-09, -9.13904e-12, 0.0, 0.0, 0.0),
    29: (0.0, 1.32029e-05, -4.09632e-08, 8.97916e-11, -2.25443e-13, 0.0, 0.0),
    30: (0.0, 1.61962e-05, -3.89656e-08, 2.38656e-11, 0.0, 0.0, 0.0),
    31: (0.0, 1.37378e-05, -4.82862e-09, -5.68009e-11, -9.94801e-14, 0.0, 0.0),
    32: (0.0, 2.48758e-06, -3.39981e-09, 1.75199e-11, -3.33691e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d29, d31, d33, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (244.446, 2.1, (1.86966, 20)),  # 1
        (138.453, 5.48, (1.59282, 68.6)),
        (0.0, 0.25, None),
        (61.328, 5.89, (1.8042, 46.5)),
        (134.84, d5, None),  # 5
        (78.158, 1.35, (1.72903, 54)),
        (17.942, 8.9, None),
        (365.6, 1.0, (1.7725, 49.6)),
        (55.633, 2.0, None),
        (-375.401, 0.95, (1.618, 63.4)),  # 10
        (23.265, 3.92, (2.00069, 25.5)),
        (89.779, 4.28, None),
        (-30.809, 0.9, (1.6968, 55.5)),
        (-44.53, d14, None),
        (0.0, 0.8, None),  # 15: stop
        (34.294, 3.34, (1.85108, 40.1)),
        (200.0, 0.2, None),
        (61.494, 3.91, (1.437, 95.1)),
        (-64.461, 0.9, (1.72916, 54.7)),
        (112.376, d20, None),  # 20
        (0.0, -1.1, None),
        (27.683, 0.9, (2.001, 29.1)),
        (17.096, 6.91, (1.497, 81.6)),
        (-5641.418, 0.2, None),
        (294.191, 5.09, (1.437, 95.1)),  # 25
        (-25.054, 0.9, (1.8061, 33.3)),
        (76.349, 0.2, None),
        (36.901, 7.5, (1.85108, 40.1)),
        (-26.27, d29, None),
        (181.468, 0.9, (1.85135, 40.1)),  # 30
        (28.363, d31, None),
        (38.518, 3.58, (1.61875, 63.7)),
        (87.096, d33, None),
        (-863.954, 4.41, (1.92286, 18.9)),
        (-47.621, 2.4, None),  # 35
        (-35.414, 1.2, (1.91082, 35.2)),
        (4138.163, 16.24, None),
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
