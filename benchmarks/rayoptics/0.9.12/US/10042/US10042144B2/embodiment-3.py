"""US10042144B2/embodiment-3: zoom lens, 8 elements, 11.33 to 21.57 mm, f/4.12 to 5.78. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (11.33, 4.12, 50.2, 13.32, 7.3, 6.54),
    2: (16.52, 4.95, 39.47, 4.99, 7.05, 10.65),
    3: (21.57, 5.78, 32.23, 0.8, 6.65, 14.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.64155, 4.73916e-05, 1.62737e-07, 1.40008e-09, -1.87105e-12),
    7: (0.0, -1.54189e-04, 1.13336e-06, -2.45846e-07, 5.69124e-09),
    15: (1.24378, -1.46625e-05, 3.23782e-06, -8.79992e-08, 2.0156e-09),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.655, 1.5, (1.816, 46.6)),  # 1
        (13.38, 5.85, None),
        (28.657, 1.5, (1.81, 41)),
        (10.44, 4.21, None),
        (13.448, 3.5, (1.92286, 20.9)),  # 5
        (18.945, d6, None),
        (20.125, 2.9, (1.81, 41)),
        (-11.173, 0.8, (1.80518, 25.4)),
        (89.402, 1.2, None),
        (0.0, 1.12, None),  # 10: stop
        (-130.308, 1.9, (1.55332, 71.7)),
        (-11.116, d12, None),
        (-22.517, 1.95, (1.48749, 70.2)),
        (-12.668, 2.16, None),
        (-10.792, 1.05, (1.73077, 40.5)),  # 15
        (-25.626, d16, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.5, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
