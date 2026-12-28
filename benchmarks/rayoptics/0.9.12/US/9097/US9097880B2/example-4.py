"""US9097880B2/example-4: zoom lens, 8 elements, 18.2 to 52.1 mm, f/3.61 to 6.7. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d5, d12, d14, d16, d20
    1: (18.2, 3.61, 36.77, 24.56, 1.46, 9.07, 2.73, 8.7, 0.478111),
    2: (35.16, 5.15, 21.15, 7.98, 0.69, 8.42, 3.08, 19.13, 0.484681),
    3: (52.1, 6.7, 14.63, 2.71, -0.07, 8.1, 3.26, 29.42, 0.432879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 9.36719e-07, -3.21408e-08, 1.76026e-10, -2.59875e-12),
    6: (0.0, 4.22453e-05, 4.59342e-07, 1.33646e-08, 0.0),
    12: (0.0, 3.16055e-04, 2.64693e-06, 1.15951e-07, 0.0),
}  # fmt: skip


def rows(d4, d5, d12, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (474.91, 2.0, (1.88202, 37.2)),  # 1
        (14.42, 2.55, None),
        (17.336, 3.0, (1.92286, 20.9)),
        (32.217, d4, None),
        (0.0, d5, None),  # 5: stop
        (10.51, 3.0, (1.6935, 53.2)),
        (28.553, 0.22, None),
        (14.847, 2.9, (1.55332, 71.7)),
        (-22.268, 0.7, (1.76182, 26.5)),
        (30.733, 0.87, None),  # 10
        (-86.184, 0.9, (1.7433, 49.3)),
        (-1723.71, d12, None),
        (452.22, 2.0, (1.80518, 25.4)),
        (-36.074, d14, None),
        (-14.559, 0.9, (1.804, 46.6)),  # 15
        (-40.088, d16, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d20, None),  # 20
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
