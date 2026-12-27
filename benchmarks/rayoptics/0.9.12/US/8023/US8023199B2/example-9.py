"""US8023199B2/example-9: zoom lens, 8 elements, 4.53 to 21.74 mm, f/3.5 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.53, 3.5, 45.54, 17.86, 1.59, 2.51),
    2: (9.8, 5.09, None, 6.3, 6.48, 3.28),
    3: (21.74, 6.0, None, 1.5, 20.27, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.48695e-04, -8.28778e-06, 3.64347e-08, 0.0),
    2: (-3.135, 1.05147e-03, 2.82178e-06, -3.13378e-07, 2.41864e-09),
    3: (0.0, -3.66588e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.53752e-04, -1.82943e-06, -4.03432e-08, 0.0),
    6: (-0.268, -3.67676e-04, 3.58032e-05, -5.87865e-06, 7.546e-07),
    7: (0.0, 5.45277e-04, 1.54624e-05, -2.83367e-06, 8.31427e-07),
    14: (0.0, 2.47487e-04, -4.26395e-06, 5.59056e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-32.955, 0.7, (1.85135, 40.1)),  # 1
        (6.7, 1.68, None),
        (10.187, 2.0, (2.0017, 20.6)),
        (28.354, d4, None),
        (0.0, 0.3, None),  # 5: stop
        (5.349, 2.0, (1.69839, 56.54)),
        (-20.502, 0.1, None),
        (10.179, 1.75, (1.83481, 42.71)),
        (-6.909, 0.6, (1.90366, 31.32)),
        (3.436, 0.6, None),  # 10
        (4.386, 1.1, (1.497, 81.54)),
        (5.639, d12, None),
        (604.034, 1.6, (1.85135, 40.1)),
        (-15.867, d14, None),
        (32.429, 1.2, (1.51633, 64.14)),  # 15
        (-27.967, 0.05, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.4, None),
        (0.0, 0.4, (1.517, 64.2)),
        (0.0, 0.36, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
