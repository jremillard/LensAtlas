"""US9874733B2/embodiment-2: zoom lens, 7 elements, 18.61 to 53.35 mm, f/3.63 to 6.48. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (18.61, 3.63, 36.28, 33.76, 4.09, 35.2),
    2: (36.0, 5.04, 20.78, 10.56, 4.05, 52.22),
    3: (53.35, 6.48, 14.36, 2.5, 3.89, 69.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 3.53242e-06, 7.70068e-07, -7.52597e-09, 3.6506e-11, -7.3392e-14),
    4: (0.751956, -1.23018e-04, 2.24191e-06, -2.91487e-08, 1.73129e-10, -4.92234e-13),
    5: (0.0, -1.52118e-04, 2.48449e-06, -3.12095e-08, 2.01923e-10, -5.36324e-13),
    6: (0.0, -1.04903e-04, 1.97658e-06, -2.58047e-08, 1.7465e-10, -4.69457e-13),
    7: (0.0, -3.24284e-05, -5.17394e-07, 1.09583e-08, -1.18572e-10, -4.60043e-13),
    8: (0.0, 6.16518e-05, -8.87476e-07, 2.7825e-08, -4.68957e-10, 2.19213e-12),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.0, 1.3, (1.62299, 58.2)),  # 1
        (13.543, 7.4, None),
        (43.153, 2.0, (1.52996, 55.8)),
        (17.497, 4.4, None),
        (16.618, 2.71, (1.607, 27)),  # 5
        (26.497, d6, None),
        (14.279, 3.7, (1.52996, 55.8)),
        (-42.584, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (31.287, 2.03, (1.62299, 58.2)),  # 10
        (-68.393, 0.15, None),
        (-837.18, 1.0, (1.90366, 31.3)),
        (13.649, d13, None),
        (-22.83, 1.24, (1.62299, 58.2)),
        (-14.61, d15, None),  # 15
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
