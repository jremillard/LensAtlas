"""US8203799B2/example-10: zoom lens, 10 elements, 5.1 to 47.878 mm, f/2.97 to 5.97. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d16, d18
    1: (5.10035, 2.9728, 40.8, 0.2478, 10.66256, 4.85984, 2.8),
    2: (14.61391, 3.9051, 14.6, 6.93566, 3.7426, 5.00342, 7.17758),
    3: (47.8779, 5.97, 4.6, 13.13911, 0.7, 19.0144, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.3697e-05, 1.2645e-07, -3.5001e-09, 2.7456e-11),
    6: (0.0, -1.7319e-04, -5.0357e-05, 1.5493e-06, -4.0112e-08),
    7: (0.0, -1.4346e-03, -1.0891e-04, 7.1179e-06, 0.0),
    8: (0.0, -6.3685e-04, -2.6576e-05, 5.5023e-07, 7.3715e-08),
    12: (-0.088, -8.4687e-04, 1.0696e-05, -9.726e-06, 1.6721e-06),
    13: (-15.2988, 1.702e-05, 2.8245e-05, -8.9484e-06, 2.0472e-06),
    17: (0.0, -1.4669e-04, 1.6635e-05, -3.7257e-07, 3.3527e-09),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.7795, 0.8, (1.94595, 17.98)),  # 1
        (12.8835, 3.2, (1.62263, 58.16)),
        (-585.5536, d3, None),
        (45.4526, 0.7, (2.0033, 28.27)),
        (5.1171, 2.2, None),  # 5
        (-21.0369, 0.7, (1.53071, 55.69)),
        (6.4036, 0.7, (1.7629, 15.8)),
        (14.2269, 0.1, None),
        (10.4388, 1.1, (1.94595, 17.98)),
        (17.2045, d10, None),  # 10
        (0.0, -0.3, None),  # 11: stop
        (4.769, 1.6, (1.58313, 59.38)),
        (-13.462, 0.1, None),
        (4.5093, 1.25, (1.6968, 55.53)),
        (12.8902, 0.3, (2.00069, 25.46)),  # 15
        (3.1309, d16, None),
        (9.8739, 1.8284, (1.53071, 55.69)),
        (5201.2141, d18, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.05089, None),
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
