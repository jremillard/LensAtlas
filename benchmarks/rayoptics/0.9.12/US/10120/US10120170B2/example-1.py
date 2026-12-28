"""US10120170B2/example-1: zoom lens, 11 elements, 9.06 to 35.69 mm, f/1.85 to 2.88. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d15, d17, d21
    1: (9.06, 1.85, 35.52, 0.31, 12.26, 5.34, 8.38, 1.4, 8.9),
    2: (16.39, 2.54, 25.03, 4.81, 3.51, 4.39, 7.6, 2.95, 13.3),
    3: (35.69, 2.88, 12.46, 15.34, 0.7, 0.31, 6.58, 10.04, 12.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.29119e-05, 8.28299e-08, -1.2026e-08, 1.04155e-10),
    11: (0.0, -4.42389e-05, 1.20948e-07, 0.0, 0.0),
    12: (0.0, 1.80026e-05, 3.00368e-07, -3.24113e-09, 2.62387e-11),
    19: (0.0, 5.63992e-05, -4.35159e-08, -9.87071e-10, 8.77351e-12),
}  # fmt: skip


def rows(d3, d9, d10, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.903, 0.85, (1.94595, 18)),  # 1
        (23.697, 3.39, (1.8042, 46.5)),
        (239.525, d3, None),
        (104.318, 0.67, (1.7725, 49.6)),
        (9.356, 4.75, None),  # 5
        (-18.059, 0.4, (1.76802, 49.2)),
        (116.691, 0.1, None),
        (30.603, 1.2, (1.95906, 17.5)),
        (717.339, d9, None),
        (0.0, d10, None),  # 10: stop
        (15.47, 2.65, (1.76802, 49.2)),
        (-45.132, 0.1, None),
        (11.775, 2.52, (1.83481, 42.7)),
        (230.169, 0.45, (1.85478, 24.8)),
        (8.338, d15, None),  # 15
        (30.731, 2.88, (1.497, 81.5)),
        (-17.952, d17, None),
        (-22.355, 0.4, (1.85135, 40.1)),
        (444.58, 0.1, None),
        (21.426, 1.94, (1.63854, 55.4)),  # 20
        (-542.945, d21, None),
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
