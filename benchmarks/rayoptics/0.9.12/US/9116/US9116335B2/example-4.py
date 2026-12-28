"""US9116335B2/example-4: zoom lens, 11 elements, 4.73 to 79.39 mm, f/3.29 to 6.08. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.73, 3.29, 35.79, 0.95, 22.0, 5.39, 5.25),
    2: (25.51, 4.68, 8.64, 19.58, 3.81, 6.27, 12.92),
    3: (79.39, 6.08, 2.79, 29.53, 0.7, 25.18, 2.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-46.8248, 9.60704e-05, 1.28596e-06, -3.56499e-08, 1.19549e-10, 6.58136e-13),
    7: (-0.440854, 4.30239e-04, 4.76441e-06, 2.85714e-07, 2.06561e-08, -6.12536e-10),
    12: (-0.254296, -1.2204e-04, 3.42432e-05, 1.02144e-06, -1.09929e-07, 2.40967e-08),
    17: (-0.365424, 1.43352e-03, -1.16264e-04, 7.55215e-06, -2.86315e-06, -9.08714e-07),
    18: (-75322.0, 7.9725e-04, -2.75252e-05, 1.2332e-05, -8.68427e-06, -1.26292e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.869, 0.6, (1.85478, 24.8)),  # 1
        (26.442, 2.95, (1.497, 81.5)),
        (160.46, 0.2, None),
        (30.623, 2.1, (1.6968, 55.5)),
        (158.033, d5, None),  # 5
        (-28.071, 0.6, (1.5311, 55.9)),
        (6.124, 4.39, None),
        (-67.086, 0.5, (1.72916, 54.7)),
        (21.276, 0.2, None),
        (10.719, 1.15, (1.92286, 18.9)),  # 10
        (16.641, d11, None),
        (3.665, 1.1, (1.55332, 71.7)),
        (4.258, 0.8, None),
        (0.0, 0.0, None),  # 14: stop
        (5.816, 0.7, (1.8, 29.8)),  # 15
        (3.786, 0.4, None),
        (5.125, 1.1, (1.5311, 55.9)),
        (-315.545, d18, None),
        (29.872, 1.65, (1.7725, 49.6)),
        (-8.437, 0.3, (1.80518, 25.4)),  # 20
        (-63.726, d21, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 3.26, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
