"""US9429767B2/table-31: zoom lens, 8 elements, 3.88 to 14.94 mm, f/2.75 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d22
    1: (3.88, 2.75, 37.37, 12.233, 1.586, 1.059, 0.368241),
    2: (8.6, 4.55, 17.62, 4.867, 0.879, 9.133, 0.363345),
    3: (14.94, 6.2, 10.17, 0.202, 4.192, 10.484, 0.358637),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -3.07472e-04, 3.16503e-05, -4.30001e-07),
    2: (0.0, -1.26881e-03, 3.27667e-05, 4.26085e-07),
    8: (0.0, -8.38272e-04, -1.24613e-05, 9.62395e-07),
    9: (0.0, 6.00926e-04, 2.94584e-06, 1.56968e-06),
    17: (0.0, 3.79177e-04, -5.85431e-05, -7.33881e-06),
    18: (0.0, 3.74928e-03, -1.50964e-04, -2.33233e-06),
}  # fmt: skip


def rows(d6, d14, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.305, 0.501, (1.61881, 63.9)),  # 1
        (6.544, 1.138, None),
        (0.0, 5.899, (1.83481, 42.7)),
        (0.0, 0.3, None),
        (23.36, 1.052, (1.94594, 18)),  # 5
        (59.916, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (4.916, 1.543, (1.497, 81.6)),
        (-10.983, 0.157, None),
        (7.179, 1.519, (1.618, 63.4)),  # 10
        (-17.067, 1.041, (1.883, 40.8)),
        (3.74, 0.478, None),
        (5.201, 1.169, (1.497, 81.6)),
        (1693.892, d14, None),
        (-226.424, 0.548, (1.435, 95)),  # 15
        (6.961, d16, None),
        (-42.365, 1.449, (1.52538, 56.3)),
        (-5.144, 0.3, None),
        (0.0, 3.9, (1.5168, 64.2)),
        (0.0, 0.1, None),  # 20
        (0.0, 0.21, (1.5168, 64.2)),
        (0.0, d22, None),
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
