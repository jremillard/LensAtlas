"""US8203799B2/example-8: zoom lens, 8 elements, 6.417 to 18.473 mm, f/2.98 to 5.97. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (6.41661, 2.9791, 34.8, 8.28392, 1.2, 0.6, 3.85489),
    2: (10.74094, 4.1204, 21.3, 3.70662, 3.76658, 2.99906, 2.6123),
    3: (18.47266, 5.97, 12.6, 0.3, 6.6353, 5.53816, 1.25861),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.6773e-04, -8.1145e-07, -7.0577e-08),
    2: (0.0, -4.3088e-04, 0.0, 0.0),
    4: (0.0, 6.9286e-04, 1.9123e-05, 8.5575e-08),
    5: (0.0, -3.238e-03, -3.2052e-04, -5.8883e-06),
    6: (0.0, -5.5496e-03, -1.2888e-05, 3.067e-06),
    10: (0.0, 5.9801e-03, -6.1655e-04, 0.0),
    14: (0.0, -5.4142e-04, 1.0651e-05, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.4558, 0.7, (1.53071, 55.69)),  # 1
        (11.2219, 0.4, (1.63387, 23.38)),
        (23.977, 0.6, (1.53071, 55.69)),
        (33.0045, d4, None),
        (6.286, 1.7, (1.85135, 40.1)),  # 5
        (-36.2083, 0.3, None),
        (0.0, 0.2, None),  # 7: stop
        (5.3791, 0.8, (1.7725, 49.6)),
        (19.3338, 0.1, (1.63387, 23.38)),
        (2.9288, d10, None),  # 10
        (-32.2264, 0.7, (1.53071, 55.69)),
        (18.6991, d12, None),
        (17.6682, 2.8, (1.7432, 49.34)),
        (-12.9541, d14, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.50083, None),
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
