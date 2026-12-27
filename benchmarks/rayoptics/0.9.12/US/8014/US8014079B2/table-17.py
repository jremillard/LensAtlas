"""US8014079B2/table-17: zoom lens, 9 elements, 4.657 to 34.936 mm, f/3.48 to 6.1. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17, d19
    1: (4.6572, 3.48399, 41.1832, 0.33, 11.4357, 5.4425, 3.9428, 0.515463),
    2: (12.7592, 4.88905, None, 6.4457, 4.9402, 11.4817, 4.2045, 0.551588),
    3: (34.9357, 6.10072, None, 13.0, 0.89, 17.0872, 3.5954, 0.596166),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 2.28372e-07, 1.08244e-06, -4.68071e-08, 1.08013e-09, -1.30881e-11, 6.55908e-14),
    5: (0.0, -4.71832e-04, -6.58602e-06, 2.20339e-06, -5.35942e-07, 3.89081e-08, -1.21974e-09),
    11: (0.0, -7.78498e-04, 1.25451e-04, -3.94153e-05, 6.86397e-06, 1.88044e-07, -1.05854e-07),
    12: (0.0, 1.54352e-03, 2.14554e-04, -6.81651e-05, 1.82498e-05, -1.58009e-06, 5.81997e-09),
    16: (0.0, 2.30584e-04, -3.36495e-05, 3.01234e-06, -6.81404e-08, 0.0, 0.0),
    17: (0.0, 4.61443e-04, -7.27211e-05, 4.89642e-06, -1.04313e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.5903, 0.1, (1.84666, 23.8)),  # 1
        (12.051, 2.9037, (1.68863, 52.8)),
        (-330.72, d3, None),
        (271.7407, 0.1, (1.8047, 41)),
        (4.4773, 2.7366, None),  # 5
        (-13.3466, 0.1, (1.816, 46.6)),
        (50.6929, 0.2447, None),
        (13.7335, 0.782, (1.94595, 18)),
        (-155.6815, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (4.5136, 2.8532, (1.51835, 70.3)),
        (-14.4482, 0.1129, None),
        (5.0862, 0.806, (1.6172, 54.1)),
        (8.1889, 0.1, (1.84666, 23.8)),
        (3.6598, d15, None),  # 15
        (12.8237, 1.221, (1.51835, 70.3)),
        (-96.3081, d17, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
