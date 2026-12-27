"""US10185131B2/example-17: zoom lens, 8 elements, 14.55 to 41.93 mm, f/3.63 to 5.78. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (14.55, 3.63, 40.425, 18.78, 11.37, 2.07),
    2: (24.74, 4.6, None, 5.3, 13.47, 5.55),
    3: (41.93, 5.78, None, 0.7, 10.5, 19.51),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 2.8538e-06, -2.56958e-08),
    7: (0.0, -4.06783e-05, -1.84936e-07),
    8: (0.225, 7.80403e-05, -1.97323e-07),
    12: (0.0, 7.34005e-06, 8.31748e-08),
    15: (0.0, 8.0847e-06, -3.91991e-09),
    16: (0.0, 9.05557e-06, 0.0),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.691, 0.9, (1.83481, 42.71)),  # 1
        (12.007, 3.97, None),
        (103.685, 0.8, (1.6935, 53.21)),
        (30.989, 0.3, None),
        (16.118, 2.2, (1.84666, 23.78)),  # 5
        (33.781, d6, None),
        (10.571, 3.14, (1.7432, 49.34)),
        (-50.17, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (-46.647, 0.5, (1.90366, 31.32)),  # 10
        (7.609, 5.55, (1.497, 81.61)),
        (-14.05, 1.7, None),
        (-21.889, 1.62, (1.94595, 17.98)),
        (-17.211, d14, None),
        (-13.283, 1.0, (1.497, 81.61)),  # 15
        (-537.461, d16, None),
        (0.0, 2.6, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
