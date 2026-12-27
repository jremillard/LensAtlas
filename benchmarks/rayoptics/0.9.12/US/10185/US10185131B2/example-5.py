"""US10185131B2/example-5: zoom lens, 10 elements, 14.28 to 41.24 mm, f/3.83 to 6.29. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.28, 3.83, 41.675, 16.17, 4.34, 1.99),
    2: (24.27, 4.99, None, 6.58, 4.19, 8.3),
    3: (41.24, 6.29, None, 0.7, 4.37, 18.39),
}

ASPHERES = {  # surface: K, A4, A6
    7: (-1.197, 3.41103e-05, 1.74365e-07),
    8: (0.0, 4.42108e-05, 0.0),
    16: (0.0, -1.1016e-04, -7.45198e-07),
    19: (0.0, -1.84016e-04, 1.79808e-07),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.385, 0.9, (1.83481, 42.71)),  # 1
        (12.341, 5.74, None),
        (-25.77, 0.8, (1.816, 46.62)),
        (-51.77, 0.3, None),
        (23.925, 1.68, (1.92286, 18.9)),  # 5
        (40.0, d6, None),
        (12.836, 3.06, (1.6935, 53.21)),
        (-50.586, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (14.521, 1.71, (1.56732, 42.82)),  # 10
        (-24.798, 1.26, (1.84666, 23.78)),
        (15.438, 2.36, None),
        (41.575, 1.0, (1.883, 40.76)),
        (8.78, 2.32, (1.57501, 41.5)),
        (-14.868, d15, None),  # 15
        (-25.316, 1.23, (1.63493, 23.9)),
        (-15.397, 2.0, None),
        (-8.948, 1.0, (1.53071, 55.69)),
        (3523.421, d19, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 20
        (0.0, 2.1, None),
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
