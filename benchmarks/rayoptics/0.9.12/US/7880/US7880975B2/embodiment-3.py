"""US7880975B2/embodiment-3: zoom lens, 11 elements, 4.34 to 128.99 mm, f/2.09 to 5.55. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d11, d16, d19
    1: (4.34, 2.09, 41.45, 0.8, 18.92, 12.99, 3.63, 5.43),
    2: (8.59, 2.61, 24.02, 7.67, 11.47, 7.17, 10.75, 7.58),
    3: (128.99, 5.55, 1.7, 29.7, 0.22, 0.73, 28.04, 0.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.690232, 2.08798e-06, 1.5247e-09, -1.66372e-12, 4.95226e-15),
    6: (53.567, 3.77703e-05, 4.79667e-06, -8.42688e-08, 5.07479e-10),
    7: (0.396248, -2.52616e-04, 1.86061e-06, 2.44011e-07, -6.90715e-09),
    12: (-1.21201, 3.04721e-04, 2.56533e-06, 1.20723e-08, 2.37557e-11),
    14: (-1349.17, 4.18104e-05, -1.16105e-05, 4.11624e-07, -4.08921e-09),
    17: (0.158077, -5.01736e-05, 1.26146e-07, -1.59819e-09, 1.42237e-11),
}  # fmt: skip


def rows(d5, d10, d11, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.765, 1.7, (1.84666, 23.9)),  # 1
        (36.943, 5.72, (1.43875, 95)),
        (-422.109, 0.1, None),
        (30.32, 5.16, (1.618, 63.3)),
        (217.098, d5, None),  # 5
        (-66.412, 1.0, (2.0033, 28.3)),
        (8.486, 3.77, None),
        (-21.436, 0.9, (1.62041, 60.3)),
        (14.912, 2.04, (1.92286, 18.9)),
        (-64.874, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (7.507, 3.68, (1.801, 35)),
        (234.148, 0.7, None),
        (90.643, 0.6, (2.0033, 28.3)),
        (5.015, 3.6, (1.497, 81.5)),  # 15
        (0.0, d16, None),
        (25.113, 4.16, (1.816, 46.6)),
        (-11.264, 0.5, (1.84666, 23.9)),
        (-22.082, d19, None),
        (0.0, 0.75, (1.51633, 64.1)),  # 20
        (0.0, 3.48, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
