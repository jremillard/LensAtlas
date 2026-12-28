"""US9335528B2/example-5: zoom lens, 14 elements, 4.35 to 140 mm, f/3.18 to 7.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23, d26
    1: (4.35, 3.18, 37.43, 0.41, 24.9, 1.75, 2.35, 5.03),
    2: (7.0, 3.61, 27.98, 3.98, 16.82, 1.7, 2.5, 8.06),
    3: (15.96, 4.6, 13.65, 11.86, 8.97, 2.03, 2.5, 14.06),
    4: (72.01, 5.65, 3.08, 26.07, 1.91, 6.71, 9.12, 12.53),
    5: (140.0, 7.1, 1.59, 28.65, 0.9, 6.0, 19.86, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.323201, 5.01652e-05, -7.97668e-06, -7.26346e-07),
    14: (38.0739, 7.07513e-04, -3.71831e-05, 0.0),
    18: (-0.016123, 1.37402e-03, -5.25649e-05, -3.59959e-07),
    19: (0.0, 8.61308e-04, -4.12336e-05, -1.17425e-06),
}  # fmt: skip


def rows(d5, d11, d20, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.451, 0.9, (1.84666, 23.9)),  # 1
        (25.778, 3.8, (1.497, 81.5)),
        (-1013.903, 0.05, None),
        (27.958, 2.2, (1.60311, 60.6)),
        (82.604, d5, None),  # 5
        (88.536, 0.45, (1.83481, 42.7)),
        (5.709, 3.8, None),
        (-19.785, 0.35, (1.83481, 42.7)),
        (19.785, 0.05, None),
        (12.271, 1.7, (1.95906, 17.5)),  # 10
        (100.103, d11, None),
        (0.0, -0.5, None),
        (7.216, 2.1, (1.4971, 81.6)),
        (-38.908, 1.34, None),
        (0.0, 0.76, None),  # 15: stop
        (7.942, 0.4, (1.84666, 23.9)),
        (5.056, 0.42, None),
        (8.016, 2.2, (1.4971, 81.6)),
        (-62.823, 0.0, None),
        (0.0, d20, None),  # 20
        (-27.161, 0.4, (1.7725, 49.6)),
        (6.182, 1.35, (1.69895, 30.1)),
        (30.566, d23, None),
        (18.968, 2.9, (1.83481, 42.7)),
        (-13.831, 0.4, (1.92286, 18.9)),  # 25
        (-45.451, d26, None),
        (-12.725, 1.0, (1.51633, 64.1)),
        (-11.48, 0.46, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 30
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
