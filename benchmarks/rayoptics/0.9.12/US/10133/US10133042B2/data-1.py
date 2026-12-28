"""US10133042B2/data-1: zoom lens, 14 elements, 4.39 to 129.02 mm, f/1.65 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (4.39, 1.65, 34.34, 0.6, 31.95, 7.15, 1.03),
    2: (44.42, 2.74, 3.86, 25.98, 6.57, 2.3, 5.88),
    3: (129.02, 4.7, 1.33, 31.55, 1.0, 7.59, 0.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.592505, -2.62511e-05, 1.63395e-07, -1.05446e-09),
    17: (-4.09575, 8.04077e-05, -2.94823e-07, 0.0),
    20: (-2.21757, 5.45268e-05, -1.17004e-06, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.601, 1.25, (1.90366, 31.3)),  # 1
        (33.475, 5.76, (1.497, 81.5)),
        (297.575, 0.1, None),
        (36.751, 4.23, (1.497, 81.5)),
        (449.604, 0.1, None),  # 5
        (33.071, 2.2, (1.497, 81.5)),
        (72.074, d7, None),
        (354.226, 0.45, (2.001, 29.1)),
        (7.094, 2.92, None),
        (-25.844, 0.4, (2.001, 29.1)),  # 10
        (35.664, 0.2, None),
        (14.224, 2.28, (1.95906, 17.5)),
        (-15.873, 0.4, (1.95375, 32.3)),
        (46.312, d14, None),
        (0.0, 1.0, None),  # 15: stop
        (11.886, 5.67, (1.6935, 53.2)),
        (-22.24, 0.16, None),
        (66.126, 0.55, (1.95375, 32.3)),
        (14.198, d19, None),
        (11.931, 3.84, (1.58313, 59.4)),  # 20
        (-11.305, 0.5, (1.92286, 18.9)),
        (-16.898, d22, None),
        (29.226, 0.5, (1.883, 40.8)),
        (8.5, 1.37, None),
        (0.0, 9.5, (1.90366, 31.3)),  # 25
        (0.0, 0.4, None),
        (10.165, 1.32, (1.58313, 59.4)),
        (28.185, 3.8, None),
        (0.0, 1.45, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
