"""US10670848B2/table-10: zoom lens, 16 elements, 18.5 to 137.1 mm, f/3.44 to 5.88. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d15, d18, d23, d28
    1: (18.5, 3.44, 39.06, 1.5, 22.266, 7.448, 3.085, 10.812, 38.000515),
    2: (69.6, 5.33, None, 26.954, 6.835, 3.683, 6.849, 5.669, 74.244127),
    3: (137.1, 5.88, None, 41.73, 3.0, 2.0, 8.533, 5.0, 80.266846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.2598, 8.34883e-06, -3.33818e-08, 1.28598e-10, -3.80577e-13),
    16: (-0.9286, -1.41128e-05, -1.42043e-08, 4.71168e-13, 0.0),
    21: (-0.3275, 6.04257e-06, 1.76635e-08, -3.55283e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d15, d18, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (162.9959, 2.0, (1.84666, 23.78)),  # 1
        (64.5555, 8.419, (1.59319, 67.9)),
        (-306.7473, 0.1, None),
        (62.8075, 5.118, (1.816, 46.62)),
        (218.0207, d5, None),  # 5
        (189.4081, 0.15, (1.55389, 38.23)),
        (165.1712, 1.2, (1.816, 46.59)),
        (13.5444, 5.538, None),
        (-34.1114, 1.0, (1.816, 46.62)),
        (58.5413, 0.562, None),  # 10
        (31.5714, 5.179, (1.84666, 23.78)),
        (-27.5725, 0.342, None),
        (-24.7465, 1.0, (1.883, 40.76)),
        (-1085.5444, d14, None),
        (0.0, d15, None),  # 15: stop
        (27.7563, 5.587, (1.56973, 66.58)),
        (-20.8159, 1.0, (1.85026, 32.35)),
        (-46.2372, d18, None),
        (91.8595, 4.279, (1.49782, 82.51)),
        (-30.3088, 2.646, None),  # 20
        (-84.0769, 1.4, (1.82199, 43.16)),
        (22.4074, 2.6, (1.84666, 23.78)),
        (36.4556, d23, None),
        (211.192, 3.515, (1.57737, 66.3)),
        (-45.7168, 0.1, None),  # 25
        (49.0134, 7.154, (1.54032, 53.56)),
        (-18.5326, 1.3, (1.90265, 35.7)),
        (-67.8485, d28, None),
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
