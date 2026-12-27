"""US8212913B2/table-23: zoom lens, 11 elements, 4.719 to 83.398 mm, f/2.92 to 5.25. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7193, 2.91879, 38.7672, 0.6, 29.9112, 6.5299, 5.5994, 0.880764),
    2: (33.0029, 3.39129, None, 24.8701, 3.5832, 4.6973, 11.898, 0.871296),
    3: (83.3978, 5.24705, None, 29.9169, 2.4032, 24.8633, 3.0057, 0.849736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -2.51875e-05, -1.14035e-06, 2.47341e-08, -5.29502e-10),
    15: (0.0, -3.0212e-04, -3.20089e-06, -2.99024e-07, 5.70906e-09),
    18: (0.0, -2.32652e-05, 1.21758e-06, -1.61391e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.02764, 0.3, (1.84666, 23.8)),  # 1
        (30.28906, 4.3495, (1.497, 81.6)),
        (926.55115, 0.15, None),
        (27.23869, 2.932, (1.75057, 48.8)),
        (60.38189, d5, None),  # 5
        (31.30607, 0.7, (2.08, 30.4)),
        (7.50435, 4.4651, None),
        (-19.17689, 0.3005, (1.6894, 40.4)),
        (17.63798, 0.7407, None),
        (17.62356, 1.6377, (1.94595, 18)),  # 10
        (-93.47757, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (8.63828, 2.201, (1.6921, 55.6)),
        (169.54109, 2.1055, None),
        (10.35891, 1.8904, (1.66924, 56.9)),  # 15
        (-8.02287, 0.3885, (1.73281, 34.1)),
        (6.70746, d17, None),
        (13.99824, 2.5, (1.5882, 59)),
        (-15.33828, 0.3, (1.847, 23.8)),
        (-31.91402, d20, None),  # 20
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d22, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
