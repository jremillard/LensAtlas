"""US8081253B2/example-7: zoom lens, 7 elements, 5.08 to 19.71 mm, f/2.71 to 6.23. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (5.08, 2.71, 39.18, 13.0, 2.6, 3.47),
    2: (8.03, 3.46, None, 7.46, 6.23, 2.94),
    3: (19.71, 6.23, None, 1.3, 18.07, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.44012e-04, -6.81498e-06, 5.22166e-08),
    2: (-1.079, 7.59676e-04, 3.19513e-06, 0.0),
    6: (-1.617, 1.55861e-03, -3.5353e-06, 0.0),
    7: (0.0, -8.59697e-05, 3.53598e-05, -1.81923e-06),
    10: (0.0, 2.43339e-03, 9.59757e-05, 3.89963e-05),
    11: (0.0, -4.22139e-04, 1.92221e-05, 0.0),
    14: (-1.578, -1.73317e-04, 8.80572e-06, 7.7493e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-58.855, 0.8, (1.8061, 40.92)),  # 1
        (6.277, 2.16, None),
        (9.471, 1.17, (1.92286, 18.9)),
        (17.0, d4, None),
        (0.0, 0.6, None),  # 5: stop
        (4.351, 1.82, (1.58313, 59.38)),
        (-20.893, 0.1, None),
        (7.239, 1.49, (1.816, 46.62)),
        (-9.912, 0.51, (1.90366, 31.31)),
        (3.664, d10, None),  # 10
        (-13.918, 0.8, (1.52542, 55.78)),
        (-14.157, 0.1, None),
        (-28.285, 1.75, (1.52542, 55.78)),
        (-7.381, d14, None),
        (0.0, 0.5, (1.54771, 62.84)),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.32, None),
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
