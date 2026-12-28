"""US8670184B2/table-5: zoom lens, 5 elements, 4.06 to 24.55 mm, f/3.5 to 6.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d15
    1: (4.06, 3.5, 44.3, 19.783, 3.095, 3.444, 0.590942),
    2: (10.23, 5.5, 20.8, 6.22, 10.855, 3.474, 0.588564),
    3: (24.55, 6.5, 8.9, 0.911, 29.033, 3.979, 0.587437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.733e-04, -9.457e-06, 4.566e-08, 0.0),
    2: (0.0, -2.616e-04, 2.795e-05, -1.254e-07, -1.183e-08),
    3: (0.0, -9.609e-04, 2.173e-06, 7.66e-07, -1.606e-08),
    4: (0.0, -5.727e-04, -9.279e-06, 7.873e-07, -1.704e-08),
    6: (-4.004, 2.546e-03, -5.515e-05, -1.155e-06, 0.0),
    7: (0.0, 2.011e-03, -1.536e-04, 3.508e-06, 0.0),
    8: (0.0, 6.914e-05, -3.458e-05, -8.442e-06, 5.878e-07),
    9: (0.0, -2.451e-03, 4.014e-04, -7.051e-05, 3.98e-06),
    10: (0.0, 7.746e-04, -3.658e-05, 1.756e-06, -2.728e-08),
    11: (0.0, 1.183e-03, -6.004e-05, 2.729e-06, -4.476e-08),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-31.665, 0.6, (1.72916, 54.7)),  # 1
        (6.449, 2.272, None),
        (8.859, 1.902, (1.63548, 23.9)),
        (19.555, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.3, 2.468, (1.4971, 81.6)),
        (-10.373, 0.05, None),
        (8.585, 2.086, (1.63548, 23.9)),
        (3.623, d9, None),
        (33.384, 1.9, (1.54358, 55.7)),  # 10
        (-17.212, d11, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
