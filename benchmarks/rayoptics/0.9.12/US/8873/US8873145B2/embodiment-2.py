"""US8873145B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.49, 3.64041, 40.6124, 15.8219, 1.6, 6.2586, 14.198602),
    2: (24.234, 5.30464, None, 6.3969, 5.8472, 7.6892, 14.198318),
    3: (40.5302, 5.82469, None, 0.6, 12.8389, 9.1453, 14.197158),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 4.35811e-06, -5.52493e-08, 3.15012e-10),
    2: (0.0, -4.4687e-05, 5.37477e-06, -2.72054e-08, 1.52878e-10),
    5: (0.0, -1e-04, -1.81378e-06, 7.03168e-08, -1.82495e-09),
    6: (0.0, -6.98193e-05, -1.9364e-06, 5.7974e-08, -1.54384e-09),
    7: (0.0, -3.81351e-05, 8.7863e-07, -5.38957e-08, 6.11761e-10),
    8: (0.0, 6.14458e-05, 6.74718e-07, -5.59248e-08, 6.79213e-10),
    15: (0.0, 0.0, 9.96846e-06, -8.92578e-07, 2.07491e-08),
    16: (0.0, 1.80305e-05, 9.84405e-06, -9.28332e-07, 2.06115e-08),
    17: (0.0, -9.02464e-07, 5.70296e-07, -3.43737e-09, -2.9893e-11),
    18: (0.0, -2.34004e-05, 2.58266e-07, 2.77198e-09, -6.07224e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.871, 0.8, (1.88202, 37.2)),  # 1
        (10.32, 5.4431, None),
        (-14.5347, 0.5, (1.59282, 68.6)),
        (-1000.0, 0.2, None),
        (19.1049, 1.0601, (2.10205, 16.8)),  # 5
        (28.5665, d6, None),
        (12.3047, 2.0148, (1.772, 50)),
        (-188.8744, 1.0, None),
        (0.0, 2.0, None),  # 9: stop
        (23.0818, 0.4, (1.90366, 31.3)),  # 10
        (7.4595, 3.3931, (1.497, 81.6)),
        (-21.5566, 1.6531, None),
        (41.5142, 1.2, (1.56732, 42.8)),
        (-564.851, d14, None),
        (-1000.0, 0.4, (1.772, 50)),  # 15
        (11.5233, d16, None),
        (51.1577, 3.3251, (1.772, 50)),
        (-46.0452, d18, None),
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
