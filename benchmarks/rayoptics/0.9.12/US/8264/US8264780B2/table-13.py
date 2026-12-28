"""US8264780B2/table-13: zoom lens, 11 elements, 4 to 38.4 mm, f/3.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d22, d26
    1: (4.0, 3.5, 40.6, 0.4, 9.065, 2.4, 3.143, 0.595441),
    2: (14.2, 5.1, 12.2, 9.037, 3.985, 7.296, 4.109, 0.604287),
    3: (38.4, 5.6, 4.6, 15.37, 1.2, 10.081, 2.45, 0.613273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.745e-04, -6.09e-05, -7.531e-06, 7.326e-08),
    12: (0.0, -1.493e-03, 1.354e-05, -2.2e-05, 1.1e-06),
    14: (-1.0, -4.342e-04, 2.04e-04, 2.1e-05, 0.0),
    15: (0.0, 9.551e-04, 2.49e-04, 1.412e-05, 0.0),
    21: (0.0, 2.832e-03, -4.894e-04, 2.688e-05, 0.0),
    22: (0.0, 2.765e-03, -5.004e-04, 1.778e-05, 6.207e-07),
}  # fmt: skip


def rows(d6, d12, d20, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.156, 0.75, (2.00069, 25.5)),  # 1
        (16.621, 0.259, None),
        (18.132, 2.187, (1.497, 81.6)),
        (459.802, 0.08, None),
        (20.88, 1.884, (1.59282, 68.6)),  # 5
        (0.0, d6, None),
        (0.0, 0.6, (1.883, 40.8)),
        (3.944, 1.339, None),
        (19.49, 0.5, (1.7725, 49.6)),
        (5.523, 0.1, None),  # 10
        (5.011, 1.1, (2.00178, 19.3)),
        (10.672, d12, None),
        (0.0, 0.6, None),  # 13: stop
        (4.072, 1.1, (1.58313, 59.5)),
        (-13.582, 0.1, None),  # 15
        (7.999, 1.1, (1.48749, 70.4)),
        (-7.999, 0.5, (1.84666, 23.8)),
        (-14.23, 0.1, None),
        (7.466, 0.5, (1.90366, 31.3)),
        (2.771, d20, None),  # 20
        (12.391, 1.2, (1.54358, 55.7)),
        (-54.696, d22, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 25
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
