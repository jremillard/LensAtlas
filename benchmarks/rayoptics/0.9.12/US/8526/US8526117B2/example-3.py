"""US8526117B2/example-3: zoom lens, 14 elements, 4.2 to 40.22 mm, f/1.85 to 2.88. RayOptics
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
    1: (4.2, 1.85, 39.58, 1.0, 17.23, 16.79, 2.3, 4.82, 4.64),
    2: (16.34, 2.62, 11.99, 14.64, 5.79, 9.64, 7.25, 7.49, 1.96),
    3: (40.22, 2.88, 4.93, 19.43, 2.5, 2.5, 12.89, 7.51, 1.94),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.4140449, -3.68984e-05, 5.18126e-07, -1.71153e-10),
    16: (0.0, 1.23695e-04, 3.46411e-07, 0.0),
    23: (0.0, 4.29614e-05, -1.03306e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.994, 1.3, (1.84666, 23.8)),  # 1
        (25.651, 6.99, (1.51633, 64.1)),
        (198.766, 0.15, None),
        (25.18, 3.75, (1.804, 46.6)),
        (79.348, d5, None),  # 5
        (43.437, 0.9, (1.883, 40.8)),
        (6.99, 3.91, None),
        (-44.516, 0.9, (1.83481, 42.7)),
        (50.833, 1.31, None),
        (-25.066, 0.8, (1.83481, 42.7)),  # 10
        (46.783, 0.15, None),
        (23.694, 2.41, (1.94595, 18)),
        (-76.15, d13, None),
        (0.0, d14, None),  # 14: stop
        (13.921, 3.73, (1.58313, 59.4)),  # 15
        (-25.124, 2.68, None),
        (41.073, 0.8, (1.84666, 23.8)),
        (11.433, 0.19, None),
        (12.399, 3.44, (1.48749, 70.2)),
        (-13.946, d20, None),  # 20
        (-18.249, 1.13, (1.84666, 23.8)),
        (-9.454, 0.7, (1.58313, 59.4)),
        (10.505, d23, None),
        (15.363, 3.8, (1.713, 53.9)),
        (-8.848, 0.8, (1.94595, 18)),  # 25
        (-17.508, d26, None),
        (0.0, 1.94, (1.51633, 64.1)),
        (0.0, 1.97, None),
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
