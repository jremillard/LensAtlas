"""US9219864B2/embodiment-2: zoom lens, 14 elements, 11.3 to 17.46 mm, f/4.64 to 5.63. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d10, d26
    1: (11.3, 4.64, 50.4, 17.02, 35.33),
    2: (14.5, 5.16, 43.29, 7.59, 41.34),
    3: (17.46, 5.63, 38.04, 1.95, 46.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -1.67479e-05, -5.40616e-08, -8.20153e-11, -3.06075e-13, 2.34339e-16),
    26: (0.0, 2.0827e-05, 5.31382e-08, 2.40645e-09, -3.84097e-11, 3.69188e-13),
}  # fmt: skip


def rows(d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.862, 1.5, (1.713, 53.9)),  # 1
        (23.31, 0.5, None),
        (23.414, 3.0, (1.52996, 55.8)),
        (14.722, 12.57, None),
        (123.956, 0.85, (1.7725, 49.6)),  # 5
        (11.755, 7.12, None),
        (-18.676, 0.86, (1.497, 81.5)),
        (-48.359, 0.15, None),
        (38.936, 3.16, (1.72047, 34.7)),
        (-57.611, d10, None),  # 10
        (-77.867, 1.88, (1.51633, 64.1)),
        (-28.186, 2.0, None),
        (35.793, 0.5, (1.91082, 35.3)),
        (10.747, 3.5, (1.60342, 38)),
        (-127.874, 2.65, None),  # 15
        (0.0, 5.25, None),  # 16: stop
        (-43.766, 0.5, (1.83481, 42.7)),
        (15.565, 3.61, (1.64769, 33.8)),
        (-36.147, 0.1, None),
        (19.132, 4.54, (1.43875, 94.9)),  # 20
        (-21.137, 1.36, None),
        (70.757, 0.7, (1.91082, 35.3)),
        (39.269, 5.44, None),
        (980.927, 0.7, (1.91082, 35.3)),
        (18.36, 5.37, (1.55332, 71.7)),  # 25
        (-23.613, d26, None),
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
