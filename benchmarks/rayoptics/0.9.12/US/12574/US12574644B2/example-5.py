"""US12574644B2/example-5: zoom lens, 14 elements, 21.63 to 67.55 mm, f/4.18 to 4.77. RayOptics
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
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d2, d10, d13, d20, d24, d28
    1: (21.63, 4.18, 42.875, 0.8, 12.98, 10.52, 3.3, 4.09, 17.58),
    2: (40.25, 4.18, 28.24, 16.24, 5.41, 3.53, 3.22, 15.06, 26.02),
    3: (67.55, 4.77, 17.75, 23.5, 2.0, 0.8, 2.0, 10.44, 60.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 3.17953e-05, -3.18674e-07, 2.33673e-09, -7.88411e-12, -1.80336e-14),
    6: (0.0, 1.6846e-05, -3.53212e-07, 2.39446e-09, -7.99465e-12, -1.57217e-14),
    12: (0.0, -1.53606e-06, 2.24564e-08, -7.45815e-12, 1.00499e-12, 0.0),
    13: (0.0, 8.6202e-06, 3.60805e-08, -6.3401e-11, 1.35691e-12, 0.0),
    19: (0.0, -2.24165e-05, -3.23444e-08, 1.07854e-10, -2.09419e-12, 1.00104e-14),
    20: (0.0, 1.80445e-05, -6.6473e-08, -4.48916e-11, -7.26821e-13, 4.37272e-15),
    23: (0.0, -4.42641e-07, -6.70181e-08, 2.03049e-11, 0.0, 0.0),
    24: (0.0, -5.55904e-07, -3.95789e-08, 3.49027e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d13, d20, d24, d28):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.347, 5.24, (1.497, 81.6)),  # 1
        (-2061.281, d2, None),
        (78.344, 1.3, (1.70709, 53.1)),
        (15.539, 9.93, None),
        (-89.663, 1.51, (1.5516, 69.2)),  # 5
        (52.339, 0.2, None),
        (37.688, 4.94, (1.794, 27.4)),
        (-387.566, 2.01, None),
        (-26.758, 1.0, (1.59282, 68.6)),
        (-1435.007, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (34.731, 3.25, (1.6935, 53.2)),
        (828.669, d13, None),
        (22.965, 1.3, (1.95375, 32.3)),
        (15.599, 12.42, (1.497, 81.6)),  # 15
        (-38.695, 0.64, None),
        (0.0, 1.0, (1.85451, 25.2)),
        (67.18, 1.76, None),
        (30.479, 6.2, (1.497, 81.5)),
        (-28.126, d20, None),  # 20
        (-42.688, 1.88, (1.94595, 18)),
        (-28.572, 0.2, None),
        (-44.322, 1.0, (1.76802, 49.2)),
        (31.74, d24, None),
        (65.955, 2.31, (1.59349, 67)),  # 25
        (274.814, 6.19, None),
        (-31.029, 1.0, (1.8042, 46.5)),
        (-38.18, d28, None),
        (0.0, 0.0, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
