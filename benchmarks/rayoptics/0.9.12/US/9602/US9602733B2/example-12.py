"""US9602733B2/example-12: zoom lens, 9 elements, 14.35 to 40.95 mm, f/3.64 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15
    1: (14.35, 3.64, 41.64, 16.82, 4.25, 4.0),
    2: (24.24, 4.45, None, 5.97, 8.81, 5.5),
    3: (40.95, 5.83, None, 0.6, 12.63, 13.84),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 6.18405e-05, 2.82992e-07, -1.72231e-09),
    4: (0.0, 8.80144e-05, 4.63885e-07, -7.09644e-10),
    7: (0.0, -6.32074e-05, -5.95081e-07, -6.00273e-09),
    11: (0.0, -1.30179e-04, -7.86812e-07, -2.63639e-08),
    15: (0.0, 6.45661e-05, -1.91054e-06, 0.0),
    17: (0.0, -3.96751e-06, 1.65529e-08, -4.60492e-11),
}  # fmt: skip


def rows(d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.253, 0.8, (1.883, 40.76)),  # 1
        (13.01, 3.5, None),
        (-39.585, 0.5, (1.854, 40.39)),
        (38.478, 0.2, None),
        (15.857, 1.5, (1.94595, 17.98)),  # 5
        (29.708, d6, None),
        (8.477, 3.0, (1.76802, 49.24)),
        (15.849, 0.6, (1.8081, 22.76)),
        (9.273, 2.0, None),
        (0.0, 1.0, None),  # 10: stop
        (17.709, 2.0, (1.76802, 49.24)),
        (-15.221, 0.4, (1.8081, 22.76)),
        (-35.312, d13, None),
        (28.845, 0.4, (1.58313, 59.38)),
        (10.847, d15, None),  # 15
        (-23.194, 2.8, (1.76802, 49.24)),
        (-15.427, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),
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
