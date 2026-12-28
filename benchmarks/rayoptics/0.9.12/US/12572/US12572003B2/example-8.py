"""US12572003B2/example-8: zoom lens, 26 elements, 11.5 to 300 mm, f/2.69 to 4.89. RayOptics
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
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d12, d17, d20, d25, d27
    1: (11.5, 2.69, 25.56, 1.58, 0.48, 47.9, 18.86, 17.35),
    2: (58.74, 2.69, 5.35, 54.97, 3.14, 1.3, 19.5, 7.26),
    3: (300.0, 4.89, 1.05, 73.23, 9.11, 1.3, 0.82, 1.71),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (-1.85704, 8.56233e-06, 2.83619e-08, -1.00661e-09, 1.26125e-11, -8.38405e-14, 2.83916e-16, -3.85184e-19),
    26: (-2.0006, -3.03212e-06, 6.95293e-09, -6.89371e-11, 4.39371e-13, -1.00503e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d17, d20, d25, d27):
    """Surfaces 1 to 49: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-175.323, 1.5, (1.755, 52.3)),  # 1
        (100.125, 0.71, None),
        (100.274, 11.17, (1.43387, 95.1)),
        (-209.573, 0.2, None),
        (201.069, 6.55, (1.43387, 95.1)),  # 5
        (-311.613, 17.37, None),
        (163.967, 7.49, (1.43387, 95.1)),
        (-264.774, 0.23, None),
        (116.283, 6.92, (1.43387, 95.1)),
        (-892.469, 0.3, None),  # 10
        (83.77, 4.77, (1.43387, 95.1)),
        (164.088, d12, None),
        (-357.882, 0.6, (1.75106, 43.1)),
        (22.031, 7.11, None),
        (-31.89, 4.31, (1.72047, 34.7)),  # 15
        (-18.139, 0.6, (1.59522, 67.7)),
        (-216.926, d17, None),
        (280.773, 3.72, (1.6131, 44.4)),
        (-39.712, 0.6, (1.8044, 39.6)),
        (-71.066, d20, None),  # 20
        (-107.226, 0.5, (1.5941, 60.5)),
        (16.738, 3.51, (1.74951, 35.3)),
        (717.122, 2.73, None),
        (-24.915, 0.5, (1.59522, 67.7)),
        (62.077, d25, None),  # 25
        (41.153, 3.84, (1.72916, 54.7)),
        (530.792, d27, None),
        (0.0, 0.3, None),  # 28: stop
        (49.322, 4.66, (1.43875, 94.9)),
        (-52.038, 0.2, None),  # 30
        (71.078, 5.0, (1.43875, 94.9)),
        (-29.847, 1.3, (1.64, 60.1)),
        (-114.886, 0.2, None),
        (61.857, 1.3, (1.64, 60.1)),
        (22.291, 33.97, None),  # 35
        (31.855, 5.24, (1.43875, 94.9)),
        (-33.471, 0.2, None),
        (65.083, 4.39, (1.43875, 94.9)),
        (-24.409, 1.2, (1.6516, 58.5)),
        (118.648, 2.1, None),  # 40
        (-189.649, 3.35, (1.673, 38.3)),
        (-21.241, 1.2, (2.001, 29.1)),
        (-175.231, 2.03, None),
        (-55.445, 2.33, (1.85478, 24.8)),
        (-28.114, 1.2, (1.8592, 33)),  # 45
        (-35.078, 4.87, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.39, None),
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
