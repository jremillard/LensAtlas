"""US8675100B2/embodiment-2: zoom lens, 12 elements, 4.647 to 43.654 mm, f/3.21 to 6.13. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21, d23
    1: (4.6471, 3.20754, 42.4452, 0.3, 16.2859, 1.5, 2.3798, 5.0037, 0.793247),
    2: (14.2377, 4.74466, None, 7.4082, 5.5822, 8.4137, 2.4889, 4.8946, 0.773327),
    3: (43.6544, 6.12716, None, 17.3332, 0.6079, 12.7778, 4.8495, 2.534, 0.758693),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 7.09435e-06, 1.39413e-08, -3.55887e-10, 1.7942e-12, 0.0, 0.0),
    5: (0.0, -9.04835e-04, 6.38967e-05, -1.99616e-06, 2.89852e-08, -1.62345e-10, 0.0),
    6: (0.0, -1.12009e-03, 1.90764e-05, 2.12713e-06, -6.28475e-08, -1.45269e-09, 0.0),
    7: (0.0, 3.91664e-05, -3.88322e-06, 4.36023e-07, -6.37301e-09, 0.0, 0.0),
    12: (0.0, -4.60614e-04, -1.66676e-05, -6.31506e-06, 2.29012e-06, -2.84467e-07, 1.58823e-08),
    13: (0.0, 2.3783e-04, -2.99392e-05, 1.26348e-05, -1.02151e-06, 6.60245e-08, 1.78751e-09),
    17: (0.0, 1.55075e-03, 1.22167e-04, -6.78885e-06, 9.45007e-07, 0.0, 0.0),
    18: (0.0, -2.46048e-04, 1.29409e-05, 2.04153e-08, -1.93577e-08, 0.0, 0.0),
    20: (0.0, 1.37841e-03, -8.9531e-05, 5.88917e-06, -2.03229e-07, 2.85975e-09, 0.0),
    21: (0.0, 1.41685e-03, -9.96748e-05, 6.44922e-06, -2.09304e-07, 2.51268e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.1452, 0.65, (1.84666, 23.8)),  # 1
        (13.3398, 0.01, (1.56732, 42.8)),
        (13.3398, 3.2686, (1.58332, 59.1)),
        (-589.9518, d4, None),
        (87.4404, 0.3, (1.84973, 40.6)),  # 5
        (5.3701, 2.9977, None),
        (-26.6953, 0.4, (1.772, 50)),
        (28.6204, 0.15, None),
        (12.9288, 1.2049, (1.94595, 18)),
        (77.4251, d10, None),  # 10
        (0.0, 0.4, None),  # 11: stop
        (4.7809, 1.9714, (1.51776, 69.9)),
        (-21.6748, 0.3805, None),
        (8.2762, 1.0491, (1.6968, 55.5)),
        (-36.8124, 0.01, (1.56732, 42.8)),  # 15
        (-36.8124, 0.3, (1.684, 31.3)),
        (4.4974, d17, None),
        (38.6214, 0.5, (1.684, 31.3)),
        (19.5551, d19, None),
        (28.6758, 1.3553, (1.58332, 59.1)),  # 20
        (-20.5708, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
