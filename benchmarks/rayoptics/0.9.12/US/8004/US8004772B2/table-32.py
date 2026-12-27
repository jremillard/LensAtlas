"""US8004772B2/table-32: zoom lens, 6 elements, 4.514 to 21.063 mm, f/2.92 to 6.12. RayOptics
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
    1: (4.5138, 2.92234, 42.966, 14.3758, 2.4307, 3.9617, 0.896327),
    2: (11.0107, 4.74573, None, 4.2462, 11.1258, 2.133, 0.863446),
    3: (21.063, 6.11588, None, 0.2, 20.7413, 1.8547, 0.871631),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.27932e-07, -4.95347e-08, 0.0, 0.0, 0.0, 0.0),
    2: (-1.15549, 9.45387e-04, 1.00448e-05, -3.40038e-06, 2.83776e-07, -9.69584e-09, 1.1752e-10),
    3: (0.0, 2.60379e-04, 6.6778e-06, -2.20806e-06, 1.70845e-07, -5.50808e-09, 6.38203e-11),
    5: (-0.233677, -3.3727e-04, 5.87427e-06, -3.18469e-06, 2.159e-07, 0.0, 0.0),
    12: (0.0, -3.84815e-04, 1.89763e-05, -9.66009e-07, 2.07197e-07, -2.90921e-09, 0.0),
    13: (0.0, -8.25767e-05, -1.37702e-05, 1.8248e-06, 5.4951e-08, 2.05096e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.2, 1.06, (1.8528, 39)),  # 1
        (5.406, 1.504, None),
        (8.597, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.378, 2.5, (1.80359, 40.8)),  # 5
        (-74.886, 0.0, None),
        (-74.886, 0.4, (1.80518, 25.5)),
        (3.798, 0.477, None),
        (12.732, 1.144, (1.7725, 49.6)),
        (-16.773, 0.3, None),  # 10
        (0.0, d11, None),  # 11: stop
        (147.88, 1.334, (1.60602, 57.4)),
        (-13.664, d13, None),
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
