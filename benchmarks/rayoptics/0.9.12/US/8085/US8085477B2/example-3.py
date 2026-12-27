"""US8085477B2/example-3: zoom lens, 7 elements, 3.213 to 8.496 mm, f/2.67 to 4.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d15
    1: (3.21274, 2.6664, 38.5, 3.84488, 0.69533, 2.09893, 0.3184),
    2: (5.21545, 3.4954, None, 1.74737, 3.16771, 1.63108, 0.31819),
    3: (8.49566, 4.9, None, 0.4985, 6.21872, 0.79564, 0.31743),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.0063, -1.1576e-02, 8.3869e-04, -7.0337e-06),
    2: (-0.2695, 2.7897e-04, -1.0745e-02, 1.6887e-03),
    3: (-0.0896, -2.2372e-02, -2.3166e-03, 6.3363e-04),
    5: (-2.7639, 3.4158e-02, -1.4938e-02, 0.0),
    7: (0.0, -1.0725e-01, 8.8637e-03, -2.3989e-02),
    8: (-0.2757, -2.0655e-02, -2.8481e-03, -4.9408e-03),
    11: (-2.4884, -7.9658e-03, 6.7559e-04, -5.4115e-05),
    12: (-1.7439, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (11.0778, 0.6, (1.48749, 70.23)),  # 1
        (2.0762, 0.4, (1.63387, 23.38)),
        (2.4441, d3, None),
        (0.0, -0.1007, None),  # 4: stop
        (1.4617, 0.5, (1.53071, 55.69)),  # 5
        (4.0227, 0.1, (1.63387, 23.38)),
        (1.4488, 0.4458, None),
        (3.777, 0.7, (1.7432, 49.34)),
        (-11.6433, d9, None),
        (-6.3244, 0.9, (1.53071, 55.69)),  # 10
        (-2.2852, d11, None),
        (-2.9817, 0.4, (1.53071, 55.69)),
        (4387.4018, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, d15, None),  # 15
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
