"""US7742235B2/table-13: zoom lens, 6 elements, 4.457 to 15.599 mm, f/2.89 to 5.77. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.4571, 2.88754, 39.966, 12.9157, 2.7747, 4.3294),
    2: (8.7833, 3.98155, None, 4.8287, 8.8214, 3.951),
    3: (15.5991, 5.77047, None, 1.356, 17.8788, 2.9048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.19386, 8.96521e-04, 4.59764e-06, -8.07084e-07, 3.88915e-08, -8.10532e-10, 1.45996e-11),
    3: (0.0, 1.02754e-04, 6.90901e-07, -9.90679e-07, 6.89435e-08, -2.14111e-09, 2.99375e-11),
    6: (-0.211148, -3.27702e-04, 2.43383e-05, -9.53606e-06, 1.06365e-06, 0.0, 0.0),
    11: (0.0, -8.31179e-04, 1.37132e-05, -1.86462e-06, 0.0, 0.0, 0.0),
    12: (0.0, -5.84551e-04, 3.54458e-06, -1.11944e-06, -1.83083e-08, 5.93006e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.24418, 1.0, (2.0114, 39.5)),  # 1
        (4.86597, 1.7791, None),
        (8.40003, 1.6, (2.14, 17)),
        (13.11235, d4, None),
        (0.0, 0.35, None),  # 5: stop
        (4.76772, 2.5, (1.80359, 40.8)),
        (-12.3233, 0.4, (1.80518, 25.5)),
        (4.28005, 0.4769, None),
        (15.25254, 1.1441, (1.7725, 49.6)),
        (-15.25254, d10, None),  # 10
        (34.991, 1.52, (1.66547, 55.2)),
        (-18.93338, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, 0.0, None),
        (0.0, 0.89301, None),  # 15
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
