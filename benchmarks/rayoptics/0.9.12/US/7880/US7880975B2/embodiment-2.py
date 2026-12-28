"""US7880975B2/embodiment-2: zoom lens, 11 elements, 4.41 to 133.55 mm, f/2.08 to 5.76. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d20
    1: (4.41, 2.08, 40.96, 0.64, 16.1, 10.84, 3.91, 6.7),
    2: (11.2, 3.02, 18.88, 11.65, 10.0, 2.76, 8.27, 9.85),
    3: (133.55, 5.76, 1.64, 33.48, 0.32, 0.89, 25.76, 0.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0157262, 6.81543e-07, -9.36881e-10, -1.39653e-13, 4.90456e-16),
    5: (-0.595662, 7.38431e-07, 2.08348e-09, 1.39412e-12, 9.59382e-16),
    7: (71.7114, 5.80513e-05, 6.28084e-06, -1.19491e-07, 8.08601e-10),
    8: (1.29222, -1.83147e-04, 3.55306e-06, 2.39677e-07, -7.25182e-09),
    13: (-0.827241, 1.28383e-04, 1.21406e-06, 3.87356e-08, -3.42505e-09),
    15: (-133.024, 3.48819e-04, -1.90377e-05, 7.4605e-07, -2.41929e-09),
    18: (4.36999, -4.16141e-05, -1.50184e-06, 4.6088e-08, -5.89428e-10),
}  # fmt: skip


def rows(d6, d11, d12, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.332, 1.7, (1.84666, 23.9)),  # 1
        (35.313, 0.3, None),
        (35.689, 5.66, (1.43875, 95)),
        (740.998, 0.1, None),
        (31.803, 4.99, (1.618, 63.3)),  # 5
        (191.478, d6, None),
        (-72.08, 1.0, (2.0033, 28.3)),
        (9.925, 3.51, None),
        (-17.186, 0.9, (1.62041, 60.3)),
        (13.285, 1.66, (1.92286, 18.9)),  # 10
        (-195.321, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.381, 3.52, (1.801, 35)),
        (868.366, 0.7, None),
        (33.106, 0.6, (2.0033, 28.3)),  # 15
        (4.669, 3.03, (1.497, 81.5)),
        (0.0, d17, None),
        (21.826, 2.4, (1.83481, 42.7)),
        (-10.216, 0.5, (1.84666, 23.9)),
        (-34.417, d20, None),  # 20
        (0.0, 0.75, (1.51633, 64.1)),
        (0.0, 1.15, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
