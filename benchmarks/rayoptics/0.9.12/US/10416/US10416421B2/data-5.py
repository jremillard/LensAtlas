"""US10416421B2/data-5: zoom lens, 19 elements, 18.51 to 193.99 mm, f/3.52 to 6.45. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d24, d27, d34
    1: (18.51, 3.52, 36.43, 0.9, 23.85, 3.24, 2.05, 11.33),
    2: (59.97, 5.14, 12.83, 27.72, 7.38, 5.21, 5.09, 25.27),
    3: (193.99, 6.45, 4.03, 53.4, 1.0, 10.29, 1.2, 41.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.78644e-06, 1.05152e-08, -1.1443e-10, 7.85577e-13),
    14: (-1.6765, 2.40641e-05, -1.75453e-08, 2.04022e-09, -1.08825e-11),
    15: (0.0, 6.89463e-06, 3.40018e-08, 1.89575e-09, -1.36559e-11),
    19: (0.0, -2.54904e-05, 5.0383e-08, -5.69915e-10, -1.60179e-12),
    29: (0.0, -2.04091e-05, -7.25882e-08, -2.97304e-09, 1.76166e-11),
}  # fmt: skip


def rows(d5, d13, d24, d27, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (88.536, 1.5, (1.95375, 32.3)),  # 1
        (57.884, 7.39, (1.497, 81.5)),
        (-785.126, 0.15, None),
        (53.245, 5.85, (1.497, 81.5)),
        (254.799, d5, None),  # 5
        (103.381, 1.4, (1.8322, 40.1)),
        (13.852, 5.94, None),
        (-25.557, 1.0, (1.83481, 42.7)),
        (59.687, 0.15, None),
        (33.564, 4.76, (1.80809, 22.8)),  # 10
        (-30.301, 1.59, None),
        (-16.774, 0.9, (1.83481, 42.7)),
        (-28.847, d13, None),
        (17.522, 3.0, (1.58313, 59.4)),
        (-261.456, 1.0, None),  # 15
        (0.0, 3.74, None),  # 16: stop
        (70.206, 1.95, (1.6516, 58.5)),
        (22.002, 1.84, None),
        (23.403, 3.6, (1.58313, 59.4)),
        (-17.07, 0.86, (1.78472, 25.7)),  # 20
        (-28.261, 1.2, None),
        (-71.939, 0.8, (1.83481, 42.7)),
        (13.892, 4.15, (1.51742, 52.4)),
        (-50.567, d24, None),
        (20.349, 1.0, (1.78472, 25.7)),  # 25
        (14.736, 3.2, (1.6968, 55.5)),
        (334.26, d27, None),
        (19.815, 0.8, (1.72, 50.2)),
        (11.529, 7.66, None),
        (-38.97, 3.88, (1.6727, 32.1)),  # 30
        (-12.216, 0.8, (1.816, 46.6)),
        (-168.935, 0.15, None),
        (32.156, 4.03, (1.5927, 35.3)),
        (177.235, d34, None),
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
