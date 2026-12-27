"""US9195032B2/example-6: zoom lens, 9 elements, 4.64 to 17.8 mm, f/2.05 to 4.86. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.64, 2.05, 41.775, 17.89, 3.99, 2.93, 1.79),
    2: (9.0, 3.22, None, 9.91, 2.4, 13.24, 1.05),
    3: (17.8, 4.86, None, 1.1, 4.21, 20.79, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.85058e-05, 4.76992e-07, -1.07358e-08, 4.32102e-11),
    2: (-0.452, -2.71303e-04, 2.00782e-08, -3.64745e-08, 0.0),
    8: (-0.324, -9.02599e-05, 7.82224e-07, 0.0, 0.0),
    9: (0.0, 2.39349e-04, -7.52152e-07, 1.06553e-08, 0.0),
    17: (0.0, -1.10231e-04, 1.86508e-06, -1.89133e-07, 0.0),
    19: (0.0, 1.70441e-03, -4.15019e-05, 5.05361e-07, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-38.01, 0.7, (1.7432, 49.34)),  # 1
        (7.423, 2.39, None),
        (0.0, 9.8, (1.83481, 42.71)),
        (0.0, 0.2, None),
        (22.864, 1.41, (1.92286, 18.9)),  # 5
        (44.118, d6, None),
        (0.0, 1.1, None),  # 7: stop
        (9.115, 2.45, (1.58313, 59.38)),
        (-25.067, 0.2, None),
        (9.466, 1.63, (1.51633, 64.14)),  # 10
        (11.964, 0.5, (1.84666, 23.78)),
        (6.71, 1.22, None),
        (237.08, 0.5, (1.69895, 30.13)),
        (14.487, 1.68, (1.58313, 59.38)),
        (-13.429, d15, None),  # 15
        (25.892, 0.7, (1.51633, 64.14)),
        (6.706, d17, None),
        (28.059, 2.25, (1.58313, 59.38)),
        (-9.015, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
