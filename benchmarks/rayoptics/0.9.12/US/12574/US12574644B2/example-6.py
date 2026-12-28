"""US12574644B2/example-6: zoom lens, 16 elements, 20.61 to 67.9 mm, f/4.11 to 4.08. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d16, d24, d28, d30
    1: (20.61, 4.11, 43.785, 0.8, 19.16, 5.82, 2.81, 13.91, 15.63),
    2: (35.28, 4.1, 31.39, 11.78, 9.8, 2.88, 1.68, 17.98, 26.29),
    3: (67.9, 4.08, 17.655, 33.95, 2.0, 1.0, 2.36, 19.18, 39.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.93352e-05, -4.22033e-07, 2.05132e-09, -4.96399e-12),
    7: (0.0, 2.49496e-05, -4.4315e-07, 2.05677e-09, -5.13689e-12),
    13: (0.0, -1.50359e-05, -1.15441e-08, -2.02309e-10, -7.28396e-13),
    14: (0.0, -8.83178e-06, 1.23163e-08, -1.83022e-10, -5.81571e-13),
    23: (0.0, -2.93397e-05, -1.72426e-08, -2.31911e-10, 8.70744e-13),
    24: (0.0, 3.26976e-05, -1.45165e-07, 4.82668e-10, -1.40647e-12),
    27: (0.0, 2.74636e-05, -2.44679e-07, 1.59636e-09, -4.78118e-12),
    28: (0.0, 2.51352e-05, -1.55019e-07, 1.02585e-09, -4.05604e-12),
}  # fmt: skip


def rows(d3, d11, d16, d24, d28, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.868, 1.7, (1.94595, 18)),  # 1
        (54.2, 7.27, (1.64, 60.2)),
        (350.152, d3, None),
        (153.171, 1.3, (1.7725, 49.6)),
        (14.703, 8.24, None),  # 5
        (-61.448, 1.17, (1.85135, 40.1)),
        (-500.0, 0.2, None),
        (54.6, 3.73, (1.85478, 24.8)),
        (-62.514, 1.23, None),
        (-30.258, 1.0, (1.651, 56.2)),  # 10
        (10576.554, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (27.708, 4.72, (1.6935, 53.2)),
        (-41.441, 2.16, None),
        (-36.371, 1.0, (1.7725, 49.6)),  # 15
        (154.01, d16, None),
        (1459.617, 2.13, (1.60311, 60.6)),
        (-51.309, 1.0, (1.84666, 23.8)),
        (678.416, 0.2, None),
        (28.504, 1.0, (1.744, 44.8)),  # 20
        (15.565, 5.5, (1.497, 81.5)),
        (4380.892, 1.77, None),
        (26.423, 6.2, (1.4971, 81.6)),
        (-21.382, d24, None),
        (-1338.244, 1.7, (1.94595, 18)),  # 25
        (-88.32, 0.2, None),
        (-83.421, 1.0, (1.76802, 49.2)),
        (30.224, d28, None),
        (-27.729, 1.0, (1.78472, 25.7)),
        (-34.13, d30, None),  # 30
        (0.0, 0.0, None),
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
