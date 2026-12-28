"""US11662560B2/example-4: zoom lens, 6 elements, 18.53 to 43.6 mm, f/4.56 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d9, d11, d13
    1: (18.53, 4.56, 33.79, 32.64, 2.37, 7.98, 29.73),
    2: (26.0, 5.17, 27.72, 18.0, 2.28, 8.08, 36.16),
    3: (43.6, 6.5, 17.4, 2.64, 2.75, 7.61, 48.88),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -4.47785e-06, 4.80655e-08, -5.32262e-10, 1.27701e-12),
    8: (0.0, -3.43112e-05, 3.14927e-08, -2.95172e-09, 4.26192e-11),
    12: (0.0, -3.22505e-05, 1.56251e-07, -1.96015e-08, 3.12929e-10),
}  # fmt: skip


def rows(d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.893, 1.0, (1.63854, 55.4)),  # 1
        (14.386, 7.03, None),
        (-85.298, 1.7, (1.5311, 55.9)),
        (97.643, 0.4, None),
        (23.337, 2.24, (1.84666, 23.8)),  # 5
        (34.716, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (16.308, 2.56, (1.7725, 49.6)),
        (-58.463, d9, None),
        (42172.073, 0.6, (1.8081, 22.8)),  # 10
        (19.038, d11, None),
        (-263.369, 2.08, (1.5311, 55.9)),
        (-27.99, d13, None),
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
