"""US9602733B2/example-9: zoom lens, 7 elements, 14.35 to 40.95 mm, f/3.64 to 5.82. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.35, 3.64, 41.77, 18.88, 3.02, 4.0),
    2: (24.24, 4.45, None, 6.77, 8.27, 5.5),
    3: (40.95, 5.82, None, 0.6, 13.62, 13.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -5.85175e-06, 7.70228e-08, -1.82684e-10),
    2: (0.0, -4.2892e-05, 5.88567e-09, -1.59461e-09),
    5: (0.0, -1.85849e-05, 6.90713e-07, -1.09294e-08),
    10: (0.0, 1.99127e-04, 4.83842e-06, -4.47976e-09),
    12: (0.0, 6.04462e-05, -7.96093e-07, 0.0),
    14: (0.0, -1.1372e-06, -3.43724e-08, 2.37205e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-394.439, 0.8, (1.854, 40.39)),  # 1
        (12.656, 3.5, None),
        (19.832, 1.5, (1.94595, 17.98)),
        (35.488, d4, None),
        (10.428, 2.01, (1.76802, 49.24)),  # 5
        (43.871, 1.0, None),
        (0.0, 2.01, None),  # 7: stop
        (36.922, 0.6, (1.8, 29.84)),
        (5.793, 3.02, (1.7432, 49.34)),
        (84.526, d10, None),  # 10
        (-174.212, 0.4, (1.58313, 59.38)),
        (19.303, d12, None),
        (5043.898, 3.3, (1.76802, 49.24)),
        (-26.88, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),  # 15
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
