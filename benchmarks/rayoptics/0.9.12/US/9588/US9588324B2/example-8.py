"""US9588324B2/example-8: zoom lens, 12 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d7, d9, d18, d22
    1: (12.4, 1.8, 45.89, 0.5, 3.5, 13.21, 5.99, 0.5),
    2: (21.04, 2.2, None, 7.93, 4.31, 6.29, 3.18, 9.04),
    3: (35.71, 2.42, None, 12.44, 3.5, 0.85, 1.86, 20.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 3.39711e-05, -1.17508e-07, 1.57393e-10),
    5: (0.0, 5.97555e-06, 1.30513e-07, 0.0),
    6: (0.0, -3.25517e-06, -6.64755e-09, 3.15978e-10),
    7: (0.0, -9.90464e-06, -6.8072e-08, 0.0),
    8: (0.0, 1.28033e-05, 6.52437e-08, 0.0),
    11: (0.0, -1.22332e-05, 8.69958e-09, 7.15023e-12),
    12: (0.0, 2.27748e-05, -2.40824e-08, 0.0),
    18: (0.0, 1.02765e-04, -2.95451e-08, 2.16311e-09),
    22: (0.0, -5.61994e-05, 7.26066e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d9, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.908, 1.2, (1.92286, 20.88)),  # 1
        (43.931, 4.48, (1.72916, 54.68)),
        (642.947, d3, None),
        (-118.552, 0.7, (1.85135, 40.1)),
        (13.345, 6.37, None),  # 5
        (113.708, 2.56, (2.0017, 20.6)),
        (-51.181, d7, None),
        (-18.25, 1.11, (1.85135, 40.1)),
        (-60.808, d9, None),
        (0.0, 1.2, None),  # 10: stop
        (18.951, 6.62, (1.7432, 49.34)),
        (-50.87, 3.85, None),
        (27.994, 6.42, (1.59201, 67.02)),
        (-14.905, 0.7, (1.92286, 20.88)),
        (-69.043, 1.86, None),  # 15
        (-78.909, 0.7, (1.85135, 40.1)),
        (14.281, 6.36, (1.58313, 59.38)),
        (-18.294, d18, None),
        (-66.732, 3.55, (1.94595, 17.98)),
        (-18.436, 0.81, None),  # 20
        (-15.123, 0.8, (1.85135, 40.1)),
        (-179.93, d22, None),
        (0.0, 4.0, (1.51633, 64.14)),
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
