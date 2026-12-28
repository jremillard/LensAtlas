"""US9581794B2/table-13: zoom lens, 10 elements, 5.5 to 63.51 mm, f/2.9 to 6.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (5.5, 2.9, 40.27, 1.0, 21.04, 3.81, 6.23, 1.151025),
    2: (19.1, 4.27, 13.45, 12.52, 6.15, 6.53, 12.92, 1.147808),
    3: (63.51, 6.28, 4.07, 26.02, 1.47, 25.69, 8.25, 1.150278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (-74.83, -1.02629e-03, 4.31567e-05, -1.03022e-06, 1.03871e-08, 0.0),
    8: (-11.327, -3.53275e-04, 1.6998e-05, -4.76578e-07, 3.44798e-09, 0.0),
    12: (0.0, -9.71418e-05, 4.48961e-06, -1.6274e-07, 0.0, 0.0),
    17: (0.0, 8.84656e-04, -2.03213e-04, 6.35024e-05, -8.83263e-06, 5.03966e-07),
    18: (0.0, 1.59633e-03, -2.15862e-04, 7.52643e-05, -1.05723e-05, 6.09112e-07),
    19: (0.0, -1.25874e-04, -4.16451e-05, 3.37612e-06, -1.17811e-07, 1.23225e-09),
    20: (0.0, -1.51957e-04, -3.95775e-05, 3.08306e-06, -1.04349e-07, 1.10718e-09),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.096, 1.0, (2.001, 29.13)),  # 1
        (18.939, 0.25, None),
        (19.466, 3.9, (1.618, 63.39)),
        (-265.62, d4, None),
        (-81.287, 0.7, (1.83481, 42.72)),  # 5
        (6.87, 2.87, None),
        (23.11, 0.8, (1.54358, 55.71)),
        (9.176, 0.14, None),
        (13.228, 1.58, (1.94594, 17.98)),
        (38.281, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (7.476, 1.39, (1.72903, 54.04)),
        (14.764, 0.1, None),
        (6.288, 2.5, (1.618, 63.39)),
        (14.173, 0.63, (2.001, 29.13)),  # 15
        (4.391, 0.24, None),
        (5.196, 1.26, (1.54358, 55.71)),
        (74.839, d18, None),
        (29.411, 2.12, (1.54358, 55.71)),
        (-75.512, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d22, None),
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
