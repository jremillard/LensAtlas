"""US8085478B2/embodiment-3: zoom lens, 7 elements, 4.02 to 19.1 mm, f/2.73 to 6.06. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.02, 2.73, 39.65, 13.05, 3.12, 4.0),
    2: (7.03, 3.81, 28.88, 6.19, 6.91, 4.02),
    3: (19.1, 6.06, 11.47, 0.42, 22.24, 3.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-256.017, 9.66865e-05, 1.8647e-06, -5.59595e-08, 3.31152e-10),
    2: (-2.50216, 1.42822e-03, -2.45712e-05, 9.9426e-07, -1.78646e-08),
    5: (-0.234319, -3.16178e-04, -6.5447e-06, 7.77388e-07, -4.10861e-08),
    13: (-659.795, 3.95186e-04, -3.30974e-05, 1.21213e-06, -1.8308e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-40.73, 1.05, (1.9, 48)),  # 1
        (6.281, 2.12, None),
        (10.941, 1.7, (1.94595, 18)),
        (22.988, d4, None),
        (5.891, 1.56, (1.9, 48)),  # 5
        (61.833, 0.2, None),
        (7.014, 1.1, (1.6968, 55.5)),
        (376.377, 0.4, (1.80518, 25.4)),
        (3.749, 0.8, None),
        (378.272, 0.9, (1.6968, 55.5)),  # 10
        (-14.946, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (47.747, 1.7, (1.6935, 53.2)),
        (-16.572, d14, None),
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
