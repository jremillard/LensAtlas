"""US8724231B2/example-5: zoom lens, 12 elements, 5.41 to 86.55 mm, f/3.07 to 5.75. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d3, d5, d12, d20, d22, d24, d26
    1: (5.41, 3.07, 32.53, 0.45, 0.6, 21.31, 5.69, 1.0, 2.3, 2.217963),
    2: (23.69, 4.43, 8.29, 0.8, 10.84, 7.45, 8.24, 5.97, 8.58, 2.225681),
    3: (86.55, 5.75, 2.28, 0.91, 17.14, 4.3, 6.56, 17.13, 2.13, 2.290582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0250717, -1.20472e-06, -6.57466e-06, 3.87504e-07, -9.80177e-09),
    13: (-0.362944, -9.47829e-05, -1.02524e-06, -1.04732e-08, 0.0),
    14: (0.0, -9.61549e-07, 0.0, 0.0, 0.0),
    23: (0.0, -9.18726e-05, 4.92067e-07, -1.16408e-08, 0.0),
}  # fmt: skip


def rows(d3, d5, d12, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.115, 1.1, (1.84666, 23.8)),  # 1
        (22.601, 5.01, (1.497, 81.5)),
        (-639.469, d3, None),
        (22.411, 3.31, (1.7725, 49.6)),
        (96.137, d5, None),  # 5
        (121.669, 1.05, (1.84954, 40.1)),
        (8.387, 3.09, None),
        (-13.033, 0.6, (1.883, 40.8)),
        (8.611, 0.1, None),
        (9.163, 2.11, (1.94595, 18)),  # 10
        (293.593, 4.8, None),
        (0.0, d12, None),
        (7.266, 3.67, (1.55332, 71.7)),
        (-530.318, 1.0, None),
        (0.0, 1.0, None),  # 15: stop
        (9.58, 0.6, (1.84666, 23.8)),
        (5.742, 1.45, None),
        (10.456, 3.47, (1.56732, 42.8)),
        (-9.352, 0.6, (1.8061, 33.3)),
        (-35.445, d20, None),  # 20
        (-15.12, 0.7, (1.7725, 49.6)),
        (118.961, d22, None),
        (12.808, 3.49, (1.48749, 70.2)),
        (-18.982, d24, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 25
        (0.0, d26, None),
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
