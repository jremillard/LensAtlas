"""US9097880B2/example-6: zoom lens, 9 elements, 18.2 to 52.1 mm, f/3.61 to 7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d7, d14, d16, d18, d22
    1: (18.2, 3.61, 36.77, 19.67, 1.31, 9.31, 2.78, 7.36, 0.513227),
    2: (35.33, 5.31, 21.05, 5.92, 0.64, 6.78, 3.81, 19.22, 0.522898),
    3: (52.1, 7.0, 14.63, 1.77, -0.03, 6.09, 4.05, 30.02, 0.543629),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 2.00154e-05, -1.02309e-08, 5.62424e-10, -1.20907e-12),
    8: (0.0, 4.40958e-05, 8.31775e-08, 1.9521e-08, 0.0),
    14: (0.0, 3.80991e-04, 1.5393e-06, 2.47609e-07, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (285.744, 0.7, (1.834, 37.2)),  # 1
        (18.42, 4.2, None),
        (-102.878, 0.7, (1.76802, 49.2)),
        (111.133, 0.12, None),
        (20.593, 2.2, (1.92286, 20.9)),  # 5
        (38.116, d6, None),
        (0.0, d7, None),  # 7: stop
        (9.854, 3.1, (1.6935, 53.2)),
        (40.931, 0.46, None),
        (16.372, 3.0, (1.55332, 71.7)),  # 10
        (-18.056, 0.7, (1.78472, 25.7)),
        (49.252, 0.58, None),
        (-45.968, 0.9, (1.76802, 49.2)),
        (145.258, d14, None),
        (-542.068, 1.5, (1.84666, 23.8)),  # 15
        (-37.397, d16, None),
        (-12.055, 0.9, (1.804, 46.6)),
        (-25.1, d18, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
