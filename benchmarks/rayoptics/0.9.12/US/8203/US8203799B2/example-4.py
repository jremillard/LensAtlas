"""US8203799B2/example-4: zoom lens, 8 elements, 5 to 15 mm, f/2.9 to 5.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.99999, 2.9, 41.1, 6.68883, 0.70196, 5.43069),
    2: (8.66004, 4.0526, 23.8, 2.86329, 7.0243, 3.57999),
    3: (14.99997, 5.9379, 14.1, 0.39997, 14.1711, 1.07174),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.349e-03, -1.2086e-05, 6.4769e-08),
    2: (0.0, 1.5919e-05, -5.4715e-06, 0.0),
    4: (0.0, 1.4657e-04, 7.1237e-05, 1.4782e-07),
    5: (-2.0128, 2.0186e-03, -5.4178e-05, -3.6814e-05),
    7: (0.0, -4.0422e-03, 1.5411e-04, -1.0696e-04),
    9: (-0.5955, -8.007e-04, -4.3732e-05, 1.1379e-05),
    12: (-1.0857, 7.8164e-04, 0.0, 0.0),
    13: (0.0, 5.0292e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.1661, 0.8, (1.53071, 55.69)),  # 1
        (8.639, 0.7, (1.7629, 15.8)),
        (18.2042, 0.8, (1.53071, 55.69)),
        (9.6743, d4, None),
        (3.2475, 1.2, (1.53071, 55.69)),  # 5
        (67.6695, 0.15, (1.63387, 23.38)),
        (3.9299, 1.1873, None),
        (0.0, 0.6, None),  # 8: stop
        (10.0527, 1.0, (1.7432, 49.34)),
        (-14.2047, d10, None),  # 10
        (-8.5167, 1.2, (1.53071, 55.69)),
        (-4.5545, d12, None),
        (-7.2248, 0.6, (1.53071, 55.69)),
        (4842.0193, 0.3, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.39127, None),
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
