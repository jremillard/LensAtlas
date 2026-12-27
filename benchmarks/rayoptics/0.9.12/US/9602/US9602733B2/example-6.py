"""US9602733B2/example-6: zoom lens, 10 elements, 14.35 to 40.93 mm, f/3.64 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.35, 3.64, 41.67, 16.83, 2.99, 4.0),
    2: (24.23, 4.45, None, 6.03, 7.64, 5.5),
    3: (40.93, 5.83, None, 0.6, 11.74, 13.48),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 5.23377e-05, 3.591e-07, -1.91143e-09),
    4: (0.0, 7.7719e-05, 5.43566e-07, -7.39929e-10),
    7: (0.0, -6.35797e-05, -5.04553e-07, -7.00706e-09),
    11: (0.0, -1.13191e-04, -8.65089e-07, -1.61655e-08),
    17: (0.0, 7.55801e-05, -1.73442e-06, 0.0),
    19: (0.0, -3.39094e-06, -1.80999e-08, 9.58656e-11),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.16, 0.8, (1.883, 40.76)),  # 1
        (12.826, 3.5, None),
        (-41.836, 0.5, (1.854, 40.39)),
        (35.413, 0.2, None),
        (15.85, 1.5, (1.94595, 17.98)),  # 5
        (30.145, d6, None),
        (8.576, 3.0, (1.76802, 49.24)),
        (15.269, 0.6, (1.8081, 22.76)),
        (9.258, 2.0, None),
        (0.0, 1.0, None),  # 10: stop
        (18.095, 2.0, (1.76802, 49.24)),
        (-14.664, 0.4, (1.8081, 22.76)),
        (-34.251, 0.6, None),
        (48.56, 1.2, (1.7725, 49.6)),
        (47.809, d15, None),  # 15
        (29.318, 0.4, (1.58313, 59.38)),
        (11.178, d17, None),
        (-23.49, 2.8, (1.76802, 49.24)),
        (-15.539, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),  # 20
        (0.0, 0.65, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
