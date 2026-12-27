"""US8462443B2/embodiment-1: zoom lens, 8 elements, 6.797 to 44.45 mm, f/3.38 to 6.26. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7966, 3.37524, 30.8736, 0.6, 17.2604, 2.4311, 7.1669, 0.497643),
    2: (14.4264, 3.90094, None, 8.603, 7.1565, 3.7617, 8.8889, 0.511974),
    3: (44.45, 6.26203, None, 17.7617, 1.3, 20.611, 2.9987, 0.495864),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.35805e-06, 3.23164e-07, 0.0, 0.0),
    5: (-2.54216, 1.28993e-03, -1.6196e-05, 3.66074e-07, -1.38864e-09),
    9: (-0.378055, 5.10493e-05, 1.60037e-05, -2.91615e-06, 2.64245e-07),
    14: (0.0, 2.8441e-05, 1.40555e-06, -3.29006e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.27352, 0.8, (1.84666, 23.8)),  # 1
        (16.49277, 3.2, (1.72916, 54.7)),
        (117.7034, d3, None),
        (-551.7828, 1.2, (1.85976, 40.6)),
        (5.89716, 1.94, None),  # 5
        (8.72337, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.53459, 2.5, (1.77377, 47.2)),
        (15.97304, 0.4, (1.80518, 25.5)),  # 10
        (3.86773, 0.5, None),
        (11.87353, 1.8, (1.72916, 54.7)),
        (-75.00131, d13, None),
        (14.48408, 1.8, (1.58913, 61.3)),
        (-104.9085, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
