"""US7593167B2/example-6: zoom lens, 6 elements, 5.8 to 22.2 mm, f/2.89 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.8, 2.89, 38.285, 16.94, 6.65, 1.3),
    2: (11.5, 3.95, None, 6.53, 6.82, 5.38),
    3: (22.2, 6.0, None, 1.5, 6.82, 13.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.96485e-04, 3.58482e-05, -9.13819e-07, 7.87055e-09),
    2: (0.0, -1.17758e-03, 2.7179e-05, -4.34015e-07, -2.58636e-08),
    6: (-0.271, -1.5577e-04, -1.24411e-05, 1.56677e-06, 0.0),
    9: (5.238, 1.1579e-03, 1.61626e-05, 1.90077e-06, 7.47798e-07),
    10: (-0.261, -2.5082e-04, -2.6163e-05, -1.29687e-06, 4.23771e-08),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-62.729, 0.7, (1.883, 40.76)),  # 1
        (5.852, 1.51, None),
        (11.451, 1.66, (2.00069, 25.46)),
        (56.559, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.483, 2.4, (1.51633, 64.14)),
        (11.667, 0.62, (1.90366, 31.32)),
        (4.172, 2.15, (1.62263, 58.16)),
        (-23.523, d9, None),
        (-4.173, 1.0, (1.497, 81.54)),  # 10
        (-6.653, d11, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.58, None),  # 15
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
