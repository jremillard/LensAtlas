"""US8379114B2/embodiment-4: zoom lens, 13 elements, 4.645 to 70.485 mm, f/3.39 to 6.1. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.6454, 3.38793, 42.3892, 0.3, 17.7, 2.1955, 4.9324, 4.8258, 0.473132),
    2: (18.6011, 5.02654, None, 12.6258, 5.4577, 9.927, 2.9361, 6.822, 0.516731),
    3: (70.4851, 6.10042, None, 23.576, 0.9788, 14.6285, 7.249, 2.5091, 0.460984),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -1.29016e-04, 2.9019e-06, -1.12455e-07, 1.26618e-09, 0.0),
    8: (0.0, -2.5873e-04, -1.88614e-05, 1.55667e-06, -7.93547e-08, 0.0),
    14: (0.0, -3.22933e-04, -2.40404e-05, -2.72257e-08, -1.34244e-07, 0.0),
    15: (0.0, 2.34703e-06, -2.88793e-05, -4.99722e-07, 0.0, 0.0),
    19: (0.0, 1.82516e-03, 8.73655e-05, 3.90359e-06, 4.73697e-08, 0.0),
    21: (0.0, 2.72307e-05, 6.2591e-06, -5.88975e-07, 2.38168e-08, 0.0),
    22: (0.0, -6.0198e-04, 4.782e-05, -2.82173e-06, 8.19441e-08, -1.60425e-09),
    23: (0.0, -6.54335e-04, 3.22551e-05, -1.06168e-06, -5.39506e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (51.5335, 0.75, (1.84666, 23.8)),  # 1
        (28.6975, 0.01, (1.56732, 42.8)),
        (28.6975, 2.6202, (1.497, 81.6)),
        (-167.0071, 0.15, None),
        (23.5615, 1.7234, (1.72916, 54.7)),  # 5
        (57.3458, d6, None),
        (26.004, 0.3, (1.85135, 40.1)),
        (5.0726, 3.6709, None),
        (-8.862, 0.3, (1.713, 53.9)),
        (102.8912, 0.15, None),  # 10
        (20.3016, 1.2341, (1.94595, 18)),
        (-54.4829, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (5.1095, 3.2609, (1.52501, 70.3)),
        (-12.4394, 0.3626, None),  # 15
        (-50.0079, 0.9939, (1.6968, 55.5)),
        (-9.4306, 0.01, (1.56732, 42.8)),
        (-9.4306, 0.4, (1.684, 31.3)),
        (14.514, d19, None),
        (213.3142, 0.5, (1.684, 31.3)),  # 20
        (15.0036, d21, None),
        (11.522, 2.0525, (1.52501, 70.3)),
        (-42.7017, d23, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
