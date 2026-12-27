"""US7859765B2/example-2: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.22 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d14
    1: (6.46, 3.22, 33.395, 0.6, 12.14, 9.38, 0.9),
    2: (10.9, 4.26, None, 3.29, 5.6, 8.05, 6.08),
    3: (18.61, 6.0, None, 0.6, 1.5, 7.22, 13.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.778, 1.5314e-04, -1.85187e-06, 8.77509e-08, -1.31368e-09),
    3: (0.0, -1.04142e-03, -2.26093e-05, -1.10204e-06, 0.0),
    4: (0.0, -5.76267e-04, -2.99028e-05, -4.64492e-07, 9.30735e-09),
    7: (0.0, -9.75685e-05, 5.99005e-06, -5.52928e-07, 2.30371e-08),
    9: (0.0, -2.12306e-04, 1.61498e-06, 1.84162e-07, 0.0),
    12: (0.0, 1.97988e-03, 3.82461e-05, 1.14127e-05, 0.0),
    13: (-6.478, -2.11125e-03, 9.00702e-05, -3.77657e-06, 7.39411e-08),
}  # fmt: skip


def rows(d4, d7, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.06, 7.2, (1.883, 40.76)),  # 1
        (0.0, 0.2, None),
        (21.209, 1.5, (1.8061, 40.92)),
        (-31.55, d4, None),
        (-11.016, 0.8, (1.883, 40.76)),  # 5
        (13.255, 1.54, (1.82114, 24.06)),
        (-39.143, d7, None),
        (0.0, -0.5, None),  # 8: stop
        (4.97, 2.3, (1.58313, 59.38)),
        (22.888, 0.58, (1.84666, 23.78)),  # 10
        (7.309, 2.5, (1.59201, 67.02)),
        (-200.331, d12, None),
        (-7.21, 1.0, (1.497, 81.54)),
        (-11.462, d14, None),
        (0.0, 0.4, (1.51633, 64.14)),  # 15
        (0.0, 0.35, None),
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
