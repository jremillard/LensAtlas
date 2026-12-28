"""US8526117B2/example-4: zoom lens, 14 elements, 5.66 to 54.22 mm, f/1.85 to 2.88. RayOptics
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
    1: (5.66, 1.85, 31.51, 1.2, 15.12, 20.38, 2.33, 4.98, 4.92),
    2: (20.0, 2.62, 9.85, 13.29, 5.24, 12.56, 7.95, 7.05, 2.85),
    3: (54.22, 2.88, 3.66, 17.52, 2.5, 2.5, 16.51, 7.94, 1.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.319676, -2.61669e-05, 2.08299e-07, 3.81647e-10),
    16: (0.0, 7.06333e-05, 1.12784e-07, 0.0),
    23: (0.0, 6.25383e-05, -1.53421e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d20, d23, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.943, 1.3, (1.84666, 23.8)),  # 1
        (28.403, 6.56, (1.51633, 64.1)),
        (5458.963, 0.15, None),
        (28.888, 6.63, (1.804, 46.6)),
        (121.639, d5, None),  # 5
        (223.127, 0.9, (1.883, 40.8)),
        (8.532, 2.88, None),
        (321.652, 0.9, (1.83481, 42.7)),
        (35.177, 1.7, None),
        (-20.286, 0.8, (1.83481, 42.7)),  # 10
        (69.172, 0.15, None),
        (27.272, 2.51, (1.94595, 18)),
        (-60.198, d13, None),
        (0.0, d14, None),  # 14: stop
        (12.522, 3.86, (1.58313, 59.4)),  # 15
        (-47.133, 2.45, None),
        (43.029, 0.8, (1.84666, 23.8)),
        (11.492, 0.46, None),
        (14.538, 3.78, (1.48749, 70.2)),
        (-18.246, d20, None),  # 20
        (-23.746, 1.51, (1.84666, 23.8)),
        (-10.973, 2.55, (1.58313, 59.4)),
        (47.41, d23, None),
        (30.958, 2.93, (1.713, 53.9)),
        (-11.279, 0.8, (1.94595, 18)),  # 25
        (-25.336, d26, None),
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
