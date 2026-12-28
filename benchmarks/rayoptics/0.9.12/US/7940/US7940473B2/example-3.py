"""US7940473B2/example-3: zoom lens, 12 elements, 5.18 to 81.78 mm, f/1.65 to 3.3. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d30
    1: (5.18, 1.65, 30.1, 0.6, 27.22139, 6.21235, 8.56027, 0.671757),
    2: (26.4, 2.87, 6.37, 19.73, 8.091, 2.15, 12.623, 0.673177),
    3: (81.78, 3.3, 2.1, 26.451, 1.37, 10.502, 4.271, 0.673221),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.946, 9.11e-05, 2.83e-07, 8e-09, 1.6e-11),
    19: (-0.459, -2.18e-04, -7.46e-07, -5.05e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.395, 1.6, (1.84666, 23.8)),  # 1
        (30.48, 6.051, (1.60311, 60.6)),
        (-207.268, 0.2, None),
        (25.255, 3.306, (1.713, 53.9)),
        (58.693, d5, None),  # 5
        (62.427, 0.75, (1.883, 40.8)),
        (7.066, 2.034, None),
        (23.199, 0.7, (1.883, 40.8)),
        (14.959, 1.789, None),
        (-20.195, 0.65, (1.713, 53.9)),  # 10
        (50.432, 0.091, None),
        (16.95, 1.666, (1.92286, 18.9)),
        (1486.433, d13, None),
        (0.0, 1.95, None),  # 14: stop
        (10.531, 3.036, (1.6935, 53.2)),  # 15
        (45.79, 3.186, None),
        (177.963, 0.6, (1.84666, 23.8)),
        (15.765, 0.595, None),
        (19.774, 2.5, (1.58313, 59.4)),
        (-135.888, d20, None),  # 20
        (17.521, 2.878, (1.65844, 50.9)),
        (-12.281, 0.6, (1.84666, 23.8)),
        (-30.482, d23, None),
        (0.0, 0.31, (1.544, 60)),
        (0.0, 1.0, (1.514, 70)),  # 25
        (0.0, 0.26, (1.544, 60)),
        (0.0, 0.31, (1.544, 60)),
        (0.0, 1.154, None),
        (0.0, 0.5, (1.49, 70)),
        (0.0, d30, None),  # 30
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
