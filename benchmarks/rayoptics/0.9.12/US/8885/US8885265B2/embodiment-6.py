"""US8885265B2/embodiment-6: zoom lens, 6 elements, 5.006 to 18.632 mm, f/3.22 to 6.82. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.0059, 3.2231, 38.4368, 13.0154, 3.7214, 3.1633, 0.419729),
    2: (9.5987, 4.41323, None, 4.7237, 8.0328, 3.2368, 0.414204),
    3: (18.6322, 6.82326, None, 0.5, 16.8399, 2.9101, 0.406339),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -2.03919e-04, 2.2929e-05, -2.16799e-06, 5.29717e-08, -3.5093e-09, 4.91636e-10, -1.40233e-11),
    4: (0.0, -6.68826e-04, 6.09261e-05, -8.82203e-06, 4.7835e-07, -8.92087e-09, 0.0, 0.0),
    9: (0.0, -2.92447e-03, -2.99795e-05, -7.63346e-05, 2.54472e-05, -3.98085e-06, 0.0, 0.0),
    11: (0.0, 2.86077e-04, -1.51602e-04, 2.29024e-05, -1.37883e-06, 2.86256e-08, 0.0, 0.0),
    12: (0.0, 1.29488e-03, -3.16584e-04, 3.82581e-05, -2.02056e-06, 3.82556e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.0569, 0.3, (1.72916, 54.7)),  # 1
        (5.5458, 1.8536, None),
        (10.2011, 1.3964, (1.6355, 23.9)),
        (23.7092, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.7554, 1.5108, (1.72916, 54.7)),
        (-6.9269, 0.5624, (1.62004, 36.3)),
        (28.5181, 0.3959, None),
        (7.6455, 1.1376, (1.6355, 23.9)),
        (3.7686, d10, None),  # 10
        (49.4261, 1.6331, (1.5431, 56)),
        (-12.0728, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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
