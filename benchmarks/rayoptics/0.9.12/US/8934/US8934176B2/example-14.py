"""US8934176B2/example-14: zoom lens, 11 elements, 10.3 to 29.1 mm, f/3.64 to 5.86. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d20
    1: (10.3, 3.64, 39.39, 17.8651, 3.7597, 15.476009),
    2: (18.75, 4.23, None, 5.8489, 2.164, 25.276313),
    3: (29.1, 5.86, None, 1.0, 1.55, 36.779204),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1972, -2.1183e-06, -2.6605e-09, 1.1966e-09, -3.0855e-11),
    13: (-8.4148, 2.7745e-05, -2.0384e-06, -2.7176e-07, -9.6003e-09),
    17: (-0.7017, 1.588e-04, 1.8851e-06, -5.0971e-08, 8.8426e-10),
}  # fmt: skip


def rows(d6, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.0, 1.8, (1.7433, 49.32)),  # 1
        (8.5722, 5.23, None),
        (-31.9974, 0.8, (1.497, 81.54)),
        (25.7099, 0.15, None),
        (16.2678, 2.16, (1.84666, 23.78)),  # 5
        (33.0579, d6, None),
        (27.356, 0.8, (1.79504, 28.69)),
        (12.7778, 2.62, (1.603, 65.44)),
        (-27.784, 3.04, None),
        (10.6214, 2.34, (1.603, 65.44)),  # 10
        (28.5797, 1.86, None),
        (0.0, 1.1, None),  # 12: stop
        (-27.4165, 1.37, (1.82115, 24.06)),
        (-17.0648, 0.8, (1.755, 52.32)),
        (21.3149, d15, None),  # 15
        (18.9858, 2.05, (1.6779, 54.89)),
        (-30.446, 0.15, None),
        (155.5536, 0.8, (1.85026, 32.35)),
        (12.8042, 2.38, (1.603, 65.44)),
        (-74.184, d20, None),  # 20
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
