"""US8526117B2/example-5: zoom lens, 14 elements, 5.01 to 74.89 mm, f/1.85 to 3.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d20, d23, d26
    1: (5.01, 1.85, 34.72, 1.32, 15.68, 28.77, 2.3, 9.14, 7.02),
    2: (20.71, 3.29, 9.52, 13.81, 5.39, 19.24, 9.63, 14.02, 2.14),
    3: (74.89, 3.8, 2.65, 18.2, 2.5, 2.5, 24.87, 14.15, 2.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.212743, -2.89364e-05, 3.60505e-08, -4.99977e-10),
    16: (0.0, 5.198e-05, 1.29888e-07, 0.0),
    23: (0.0, 4.81034e-05, -5.23276e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.988, 1.3, (1.84666, 23.8)),  # 1
        (27.921, 7.21, (1.51633, 64.1)),
        (58650.511, 0.15, None),
        (26.274, 4.1, (1.804, 46.6)),
        (92.993, d5, None),  # 5
        (108.709, 0.9, (1.883, 40.8)),
        (8.733, 3.67, None),
        (-255.028, 0.9, (1.83481, 42.7)),
        (31.082, 2.03, None),
        (-20.217, 0.8, (1.83481, 42.7)),  # 10
        (143.249, 0.15, None),
        (34.787, 2.58, (1.94595, 18)),
        (-47.845, d13, None),
        (0.0, d14, None),  # 14: stop
        (13.587, 3.86, (1.58313, 59.4)),  # 15
        (-130.486, 2.58, None),
        (30.426, 0.83, (1.84666, 23.8)),
        (11.592, 0.37, None),
        (13.977, 3.46, (1.48749, 70.2)),
        (-24.643, d20, None),  # 20
        (-31.192, 1.17, (1.84666, 23.8)),
        (-13.69, 0.7, (1.58313, 59.4)),
        (26.776, d23, None),
        (24.699, 3.26, (1.713, 53.9)),
        (-12.504, 0.8, (1.94595, 18)),  # 25
        (-25.293, d26, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, 1.98, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
