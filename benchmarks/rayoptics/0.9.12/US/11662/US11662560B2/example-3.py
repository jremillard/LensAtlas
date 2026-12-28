"""US11662560B2/example-3: zoom lens, 7 elements, 20.01 to 43.64 mm, f/4.6 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d15
    1: (20.01, 4.6, 31.79, 30.36, 1.63, 4.57, 32.94),
    2: (28.0, 5.23, 26.01, 15.77, 1.73, 4.46, 38.93),
    3: (43.64, 6.5, 17.38, 2.7, 1.94, 4.26, 50.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.06687e-05, -2.4019e-07, 2.29892e-09, -6.11185e-12),
    4: (0.0, -9.59718e-06, -2.74436e-07, 2.73461e-09, -7.90906e-12),
    14: (0.0, -1.65669e-04, -5.36961e-07, -3.86282e-08, 9.59619e-10),
    15: (0.0, -7.58667e-05, -5.73278e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.041, 1.0, (1.6779, 55.3)),  # 1
        (14.587, 6.28, None),
        (-123.45, 1.7, (1.5311, 55.9)),
        (83.324, 0.4, None),
        (22.516, 1.98, (2.00069, 25.5)),  # 5
        (30.884, d6, None),
        (111.17, 1.73, (1.72916, 54.7)),
        (-49.476, 1.0, None),
        (0.0, 1.5, None),  # 9: stop
        (15.304, 2.5, (1.72916, 54.7)),  # 10
        (55.762, d11, None),
        (-414.445, 0.7, (1.85478, 24.8)),
        (21.52, d13, None),
        (-24.745, 2.37, (1.5439, 56.1)),
        (-13.273, d15, None),  # 15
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
