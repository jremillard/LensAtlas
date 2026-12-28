"""US10288856B2/example-6: zoom lens, 22 elements, 4.85 to 174.58 mm, f/1.76 to 3.9. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.76, 33.36, 0.6, 59.56, 16.71, 4.52),
    2: (28.43, 3.22, 6.215, 37.2, 18.71, 8.68, 16.79),
    3: (174.58, 3.9, 1.025, 54.82, 1.95, 19.93, 4.68),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 4.91439e-05, -2.33489e-07, -1.93507e-10),
    20: (0.0, -2.01479e-05, 4.07274e-08, 0.0),
    21: (0.0, 3.67763e-05, 3.98627e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (761.763, 1.46, (1.755, 52.32)),  # 1
        (72.038, 10.97, (1.43875, 94.93)),
        (-215.403, 0.1, None),
        (142.899, 1.0, (1.64, 60.08)),
        (55.732, 9.9, (1.43875, 94.93)),  # 5
        (1313.534, 0.37, None),
        (59.296, 7.56, (1.43875, 94.93)),
        (-678.534, 0.1, None),
        (48.781, 5.53, (1.43875, 94.93)),
        (160.099, d10, None),  # 10
        (57.257, 1.0, (1.76802, 49.24)),
        (7.632, 5.45, None),
        (-11.8, 0.52, (1.497, 81.54)),
        (13.743, 3.0, (1.801, 34.97)),
        (-212.524, 1.7, None),  # 15
        (-13.906, 0.5, (1.43875, 94.93)),
        (-96.565, 3.22, (1.64, 60.08)),
        (-21.289, d18, None),
        (0.0, 1.2, None),  # 19: stop
        (19.635, 5.0, (1.497, 81.54)),  # 20
        (-36.958, 0.2, None),
        (1489.642, 0.7, (1.6516, 58.55)),
        (19.461, 5.3, (1.43875, 94.93)),
        (-23.588, 1.54, None),
        (-97.248, 0.6, (1.64, 60.08)),  # 25
        (32.827, d26, None),
        (24.918, 3.2, (1.43875, 94.93)),
        (-26.336, 0.5, None),
        (25.009, 3.2, (1.43875, 94.93)),
        (-21.7, 0.6, (1.72916, 54.68)),  # 30
        (55.0, d31, None),
        (56.731, 0.6, (1.72916, 54.68)),
        (7.785, 3.0, (1.51633, 64.14)),
        (-79.881, 2.61, None),
        (16.0, 0.8, (1.6779, 55.34)),  # 35
        (7.84, 2.5, (1.43875, 94.93)),
        (-63.424, 2.14, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
