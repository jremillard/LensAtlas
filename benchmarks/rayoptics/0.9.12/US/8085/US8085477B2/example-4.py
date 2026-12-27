"""US8085477B2/example-4: zoom lens, 6 elements, 3.208 to 8.498 mm, f/2.8 to 4.96. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d14
    1: (3.20817, 2.8, 38.6, 4.40441, 0.70238, 2.34699, 0.31908),
    2: (5.20791, 3.571, None, 1.99042, 3.3289, 1.76365, 0.31892),
    3: (8.49756, 4.9593, None, 0.49719, 6.38409, 0.79712, 0.31949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0072, -8.4176e-03, 6.0152e-04, -9.5239e-06),
    2: (-0.2123, 5.9345e-03, -6.9656e-03, 8.9529e-04),
    3: (-0.0963, -1.5661e-02, -6.1079e-04, 2.5551e-04),
    5: (-3.0798, -5.8494e-02, -1.3279e-03, 0.0),
    6: (0.0, -2.0496e-01, -4.6932e-03, -3.5456e-02),
    7: (-0.3207, -5.2269e-02, 1.946e-02, -4.1231e-02),
    8: (-0.0871, 7.0844e-03, 3.6181e-02, -2.366e-02),
    10: (-2.4635, -4.7892e-03, 1.7045e-04, -9.9897e-06),
    11: (-1.839, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (13.6772, 0.6, (1.53071, 55.69)),  # 1
        (2.6296, 0.5, (1.63387, 23.38)),
        (3.0916, d3, None),
        (0.0, -0.0962, None),  # 4: stop
        (2.4133, 0.6892, (1.63259, 23.27)),  # 5
        (1.2886, 0.2054, None),
        (1.8724, 0.8301, (1.53071, 55.69)),
        (-3.6942, d8, None),
        (-6.5652, 1.0, (1.53071, 55.69)),
        (-2.3968, d10, None),  # 10
        (-2.5139, 0.4, (1.53071, 55.69)),
        (1943.1013, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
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
