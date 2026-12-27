"""US8446520B2/embodiment-8: zoom lens, 10 elements, 5.264 to 12.367 mm, f/2.08 to 2.78. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.264, 2.07513, 45.6219, 23.4665, 4.4715, 4.2446, 4.5276, 0.880652),
    2: (8.0389, 2.35485, None, 9.9195, 4.1353, 4.932, 6.2121, 0.880378),
    3: (12.3667, 2.77604, None, 1.5, 3.0, 6.0621, 8.8993, 0.874265),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.96432, 3.86726e-04, -1.20023e-06, 1.44052e-08, -2.31846e-11, 2.49554e-19),
    5: (3.2767, -2.62488e-04, -8.11789e-06, 1.84716e-07, -1.1485e-08, -7.28049e-20),
    10: (-0.152083, -1.97624e-04, 3.78296e-06, -3.31425e-07, 9.40208e-09, 0.0),
    17: (0.0, 3.29937e-05, 2.467e-06, -7.44412e-07, 5.43571e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.882, 1.85, (1.8047, 41)),  # 1
        (7.916, 4.841, None),
        (12.749, 2.0, (1.94595, 18)),
        (16.635, d4, None),
        (11.926, 1.632, (1.80359, 40.8)),  # 5
        (81.443, 0.005, (1.56732, 42.8)),
        (81.443, 0.5, (1.8061, 33.3)),
        (14.072, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (10.574, 3.0, (1.68863, 52.8)),  # 10
        (-38.116, 0.3, None),
        (11.727, 1.625, (1.83481, 42.7)),
        (-17.692, 0.005, (1.56732, 42.8)),
        (-17.692, 0.894, (1.7552, 27.5)),
        (5.847, d15, None),  # 15
        (20.085, 1.287, (1.60602, 57.4)),
        (-46.855, d17, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d19, None),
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
