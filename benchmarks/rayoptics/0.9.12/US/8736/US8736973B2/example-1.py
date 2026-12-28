"""US8736973B2/example-1: zoom lens, 7 elements, 5 to 19 mm, f/2.06 to 5.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (5.0, 2.06, 34.21, 15.46, 3.69, 2.27),
    2: (9.7, 4.0, 21.78, 6.6, 9.84, 2.18),
    3: (19.0, 5.5, 11.53, 1.99, 21.78, 1.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.88618e-04, 6.44928e-06, -6.21908e-08, -6.47132e-14),
    2: (-2.34707, 1.05626e-03, -2.43088e-05, 1.14036e-06, -1.85511e-08),
    6: (-0.183908, -2.23674e-04, 2.76144e-09, -1.83041e-07, -4.63046e-09),
    7: (4867.18, -5.3513e-05, -6.71896e-07, 4.03626e-07, -4.2351e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.2, (1.84954, 40.1)),  # 1
        (5.548, 2.31, None),
        (10.293, 1.6, (1.92286, 18.9)),
        (21.778, d4, None),
        (0.0, 0.5, None),  # 5: stop
        (6.486, 2.3, (1.7433, 49.3)),
        (275.04, 0.2, None),
        (6.768, 1.65, (1.7725, 49.6)),
        (48.2, 0.5, (2.00069, 25.5)),
        (3.987, 1.65, None),  # 10
        (11.981, 1.4, (1.83481, 42.7)),
        (65.41, 0.6, None),
        (0.0, d13, None),
        (16.391, 1.7, (1.48749, 70.2)),
        (-21.482, d15, None),  # 15
        (0.0, 0.95, (1.51633, 64.1)),
        (0.0, 1.05, None),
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
