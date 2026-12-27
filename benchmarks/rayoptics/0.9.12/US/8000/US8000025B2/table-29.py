"""US8000025B2/table-29: zoom lens, 11 elements, 4.587 to 52.489 mm, f/3.45 to 5.62. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (4.5865, 3.44725, 41.0129, 0.3, 18.5253, 5.3803, 2.5281, 0.916126),
    2: (14.9965, 4.69828, None, 9.8706, 6.1613, 3.7677, 8.9874, 0.881005),
    3: (52.4889, 5.6211, None, 21.5407, 1.0, 11.8523, 5.5237, 0.870698),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.68914e-06, -9.9341e-10, -8.2988e-11, 4.79336e-13, 0.0),
    14: (-1.97925, -1.09715e-03, -1.81257e-04, 5.09203e-07, -1.71341e-06, 0.0),
    18: (0.0, -3.54076e-04, 7.33046e-05, -1.0018e-05, 6.97991e-07, -1.86608e-08),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.7784, 0.75, (1.85139, 23.6)),  # 1
        (15.0508, 0.01, (1.56732, 42.8)),
        (15.0508, 4.5517, (1.58913, 61.2)),
        (-2009.8687, d4, None),
        (52.2217, 0.4, (1.95534, 29.4)),  # 5
        (5.6814, 3.0742, None),
        (-23.9114, 0.4, (1.72668, 53.6)),
        (14.2289, 0.15, None),
        (10.8902, 1.6234, (1.94595, 18)),
        (165.4849, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (4.1871, 2.6579, (1.49171, 69.9)),
        (-22.4653, 0.2, None),
        (6.6079, 1.5442, (1.71418, 29.7)),
        (-18.3456, 0.01, (1.56732, 42.8)),  # 15
        (-18.3456, 0.4, (2.0008, 24.4)),
        (4.7298, d17, None),
        (9.7662, 1.3618, (1.5176, 63.5)),
        (23.4533, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
