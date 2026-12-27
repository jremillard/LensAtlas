"""US8004772B2/table-38: zoom lens, 6 elements, 4.52 to 25.497 mm, f/2.92 to 7.49. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.5204, 2.92132, 41.3621, 14.3758, 2.2899, 4.5197, 0.904646),
    2: (11.0121, 5.03801, None, 4.8086, 11.5361, 2.2129, 0.881094),
    3: (25.4968, 7.49395, None, 0.2, 25.6839, 1.6481, 0.858735),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.92866e-06, -2.59806e-07, 0.0, 0.0, 0.0, 0.0),
    2: (-1.12457, 9.6524e-04, 7.72275e-06, -3.45452e-06, 2.84301e-07, -9.70703e-09, 1.17484e-10),
    3: (0.0, 2.90216e-04, 7.3056e-06, -2.22065e-06, 1.70191e-07, -5.52242e-09, 6.43532e-11),
    5: (-0.232994, -3.3763e-04, 2.7987e-06, -3.71831e-06, 3.04308e-07, 0.0, 0.0),
    12: (0.0, -3.9827e-04, 1.52053e-05, -8.64592e-07, 2.48416e-07, -4.83203e-09, 0.0),
    13: (0.0, 1.48124e-04, -1.28334e-05, 2.23453e-06, 2.99201e-08, 1.47871e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.268, 1.06, (1.8528, 39)),  # 1
        (5.431, 1.504, None),
        (8.758, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.348, 2.5, (1.80359, 40.8)),  # 5
        (154.36, 0.0, None),
        (154.36, 0.4, (1.80518, 25.5)),
        (3.786, 0.477, None),
        (12.801, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-21.934, 1.334, (1.60602, 57.4)),
        (-8.75, d13, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d15, None),  # 15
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
