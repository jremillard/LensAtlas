"""US8243370B2/example-1: zoom lens, 7 elements, 4.94 to 21.85 mm, f/2.06 to 5.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16
    1: (4.94, 2.06, 38.18, 22.49, 4.17, 3.55),
    2: (13.39, 3.64, 19.07, 5.83, 15.56, 3.52),
    3: (21.85, 5.1, 11.96, 2.05, 26.96, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-754512000.0, -1.32965e-04, 2.62075e-06, -2.16164e-08, 5.85538e-11),
    2: (-2.06015, 5.83062e-04, -7.90703e-06, 2.14886e-07, -2.27615e-09),
    7: (-0.203607, -7.7629e-05, -1.74688e-07, -1.69755e-07, 2.201e-09),
    8: (990.155, -1.4713e-05, -3.47189e-06, 1.71944e-08, -8.31011e-09),
    15: (0.128502, -7.91998e-06, -1.79352e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34077.164, 1.4, (1.84954, 40.1)),  # 1
        (6.147, 2.37, None),
        (11.574, 2.3, (1.94595, 18)),
        (23.631, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (0.0, 0.4, None),
        (8.527, 2.7, (1.6779, 55.3)),
        (142.944, 0.2, None),
        (7.193, 1.9, (1.51633, 64.1)),
        (22.221, 1.0, (1.80518, 25.4)),  # 10
        (4.997, 2.6, None),
        (11.645, 1.85, (1.51823, 58.9)),
        (-35.764, 0.35, None),
        (0.0, d14, None),
        (17.304, 2.0, (1.58913, 61.3)),  # 15
        (75.747, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.6, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
