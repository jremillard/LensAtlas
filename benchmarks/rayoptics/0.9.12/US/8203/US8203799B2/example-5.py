"""US8203799B2/example-5: zoom lens, 7 elements, 3.202 to 9.602 mm, f/2.8 to 5.57. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10
    1: (3.2024, 2.8, 38.6, 5.7586, 0.70762, 1.81426),
    2: (5.52859, 3.7887, 21.7, 2.49827, 3.32057, 1.47518),
    3: (9.60234, 5.5747, 12.9, 0.66791, 6.80144, 0.81259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.8846e-03, 2.2647e-04, 2.3414e-06, -3.9356e-07),
    2: (0.0, -4.8072e-03, 3.0333e-04, 0.0, 0.0),
    3: (0.0, -6.5726e-03, 5.1667e-04, 5.6274e-06, 0.0),
    5: (-1.603, 3.0923e-02, 1.6127e-03, 0.0, 0.0),
    7: (-0.406, -5.61e-02, 1.5153e-01, -1.1741e-01, 0.0),
    8: (0.485, 5.732e-02, -2.8906e-02, 3.1993e-02, 0.0),
    10: (-4.1496, -1.604e-02, 2.057e-03, -1.3561e-04, 0.0),
    11: (-1.4067, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-25.0151, 0.4, (1.53071, 55.69)),  # 1
        (3.9483, 0.5, (1.63387, 23.38)),
        (5.6397, d3, None),
        (0.0, -0.2, None),  # 4: stop
        (1.9153, 1.0, (1.53071, 55.69)),  # 5
        (10.0969, 0.1, (1.63387, 23.38)),
        (2.9847, 0.5, (1.53071, 55.69)),
        (6.2567, d8, None),
        (-21.0886, 1.1, (1.53071, 55.69)),
        (-2.5941, d10, None),  # 10
        (-2.8381, 0.4, (1.53071, 55.69)),
        (1205.8829, 0.2, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.31809, None),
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
