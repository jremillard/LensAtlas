"""US8885265B2/embodiment-8: zoom lens, 6 elements, 5.207 to 19.296 mm, f/3.18 to 6.8. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2066, 3.17572, 37.3449, 11.7411, 3.7176, 3.1878, 0.421949),
    2: (10.0505, 4.48077, None, 4.6022, 8.795, 2.5819, 0.402021),
    3: (19.2959, 6.79518, None, 0.5, 16.7944, 3.011, 0.383503),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -1.17112e-04, 2.37957e-05, -1.22796e-05, 2.21716e-06, -2.05357e-07, 9.41647e-09, -1.65687e-10),
    4: (0.0, -5.27621e-04, -2.25926e-05, 1.36457e-06, -1.80739e-07, 7.12765e-09, 0.0, 0.0),
    9: (0.0, -4.8288e-03, 9.2157e-05, -2.11066e-04, 3.04428e-05, -2.65326e-07, 0.0, 0.0),
    11: (0.0, 4.38921e-04, -5.78879e-05, 7.93736e-06, -3.54399e-07, 5.96978e-09, 0.0, 0.0),
    12: (0.0, 9.02012e-04, -1.28252e-04, 1.38821e-05, -5.94293e-07, 9.68741e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (111.4066, 0.1, (1.72916, 54.7)),  # 1
        (5.0772, 1.3898, None),
        (7.9114, 1.5128, (1.6069, 27)),
        (19.4565, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.2019, 1.6906, (1.72916, 54.7)),
        (-6.2509, 0.4, (1.62004, 36.3)),
        (15.7302, 0.4516, None),
        (7.2946, 0.8009, (1.6069, 27)),
        (3.6597, d10, None),  # 10
        (84.4996, 1.5476, (1.52996, 55.8)),
        (-12.0426, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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
