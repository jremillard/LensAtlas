"""US10288856B2/example-2: zoom lens, 21 elements, 4.82 to 144.54 mm, f/1.6 to 3.3. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d29
    1: (4.82, 1.6, 34.855, 0.6, 66.37, 16.39, 2.99),
    2: (26.36, 2.99, None, 43.96, 23.02, 6.68, 12.69),
    3: (144.54, 3.3, None, 65.81, 1.16, 9.87, 9.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 6.42244e-05, -2.72946e-07, 5.7705e-10, 0.0),
    10: (0.0, 3.80243e-06, 0.0, 0.0, 0.0),
    18: (0.0, -7.57698e-06, -2.29413e-08, 3.73082e-10, -1.5555e-12),
    19: (0.0, 4.70246e-05, 2.21108e-08, 4.01297e-10, -1.0103e-12),
}  # fmt: skip


def rows(d8, d16, d24, d29):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (317.592, 1.46, (1.755, 52.32)),  # 1
        (69.935, 12.23, (1.43875, 94.93)),
        (-219.017, 0.1, None),
        (81.779, 1.0, (1.64, 60.08)),
        (50.144, 8.22, (1.43875, 94.93)),  # 5
        (682.576, 0.1, None),
        (48.467, 7.26, (1.43875, 94.93)),
        (569.238, d8, None),
        (-79.376, 1.0, (1.76802, 49.24)),
        (10.133, 6.4, None),  # 10
        (-12.465, 0.5, (1.497, 81.54)),
        (45.631, 2.85, (1.801, 34.97)),
        (-27.254, 0.1, None),
        (-29156753.884, 0.5, (1.43875, 94.93)),
        (15.53, 2.38, (1.64, 60.08)),  # 15
        (46.24, d16, None),
        (0.0, 1.2, None),  # 17: stop
        (17.709, 4.36, (1.497, 81.54)),
        (-154.026, 0.7, None),
        (-93.211, 0.7, (1.6516, 58.55)),  # 20
        (28.527, 5.3, (1.43875, 94.93)),
        (-20.759, 0.76, None),
        (56.517, 0.6, (1.64, 60.08)),
        (20.574, d24, None),
        (16.178, 4.21, (1.43875, 94.93)),  # 25
        (-30.092, 0.1, None),
        (18.854, 4.74, (1.43875, 94.93)),
        (-16.261, 0.5, (1.72916, 54.68)),
        (25.35, d29, None),
        (-34.158, 3.0, (1.72916, 54.68)),  # 30
        (-15.236, 3.0, (1.51633, 64.14)),
        (-62.457, 0.2, None),
        (12.845, 0.8, (1.6779, 55.34)),
        (5.297, 5.18, (1.43875, 94.93)),
        (273.688, 1.7, None),  # 35
        (0.0, 2.12, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
