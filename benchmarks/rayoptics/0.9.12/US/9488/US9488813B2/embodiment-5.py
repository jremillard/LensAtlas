"""US9488813B2/embodiment-5: zoom lens, 18 elements, 1 to 2.745 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d2, d10, d12, d23, d25, d33, d35
    1: (0.9999, 2.92252, 41.405, 0.0202, 0.2496, 0.5669, 0.0417, 0.2467, 0.0202, 0.483425),
    2: (1.6569, 2.9209, None, 0.3185, 0.2528, 0.234, 0.0861, 0.0871, 0.1064, 0.898412),
    3: (2.7455, 2.92378, None, 1.0025, 0.295, 0.0663, 0.0599, 0.0557, 0.3791, 1.156393),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.99113e-02, 3.67766e-02, 1.45427e-01, -2.90987e-01),
    6: (0.0, -7.04614e-02, -4.00806e-03, -7.44474e-02, -3.28602e-01),
    17: (0.0, 2.20636e-02, -1.98617e-02, 9.51305e-02, -5.27705e-01),
    18: (0.0, -1.99548e-02, 5.35999e-02, -2.02944e-01, -2.72783e-01),
    22: (0.0, -3.89066e-01, -9.49243e-02, -8.66886e-01, 1.87708e+00),
    23: (0.0, 5.93174e-02, -2.15146e-01, 2.50322e-01, -1.04512e-03),
    28: (0.0, -2.09188e-01, -2.15261e-01, 5.66262e-02, -3.91742e+00),
    29: (0.0, 1.89495e-01, 2.03738e-02, 2.2984e+00, -8.10091e+00),
}  # fmt: skip


def rows(d2, d10, d12, d23, d25, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2.0801, 0.2953, (1.59349, 67)),  # 1
        (10.3889, d2, None),
        (3.0261, 0.0566, (2.00069, 25.5)),
        (0.7861, 0.3379, None),
        (-2.8065, 0.0445, (1.61881, 63.9)),  # 5
        (2.1151, 0.0043, None),
        (1.5232, 0.1695, (1.92049, 20.4)),
        (-3.4407, 0.0335, None),
        (-1.8936, 0.0301, (1.93985, 31.6)),
        (-2.4392, d10, None),  # 10
        (-1.0836, 0.0364, (1.713, 53.9)),
        (-4.9528, d12, None),
        (1.2426, 0.1959, (1.95375, 32.3)),
        (-5.2489, 0.0283, (1.91285, 18.6)),
        (-5.778, 0.0405, None),  # 15
        (0.0, 0.0832, None),  # 16: stop
        (-5.7746, 0.0283, (1.7725, 49.5)),
        (3.6293, 0.0405, None),
        (0.8625, 0.2756, (1.618, 63.4)),
        (-1.3123, 0.0283, (1.93194, 23.1)),  # 20
        (1.1204, 0.0282, None),
        (1.1295, 0.1129, (1.85135, 40.1)),
        (-139.7057, d23, None),
        (5.4753, 0.0283, (1.80518, 25.5)),
        (1.5388, d25, None),  # 25
        (0.9521, 0.3405, (1.59282, 68.6)),
        (-1.4071, 0.0208, None),
        (-16.2719, 0.0293, (1.76801, 49.2)),
        (1.5252, 0.0724, None),
        (3.7246, 0.0573, (1.70656, 25.4)),  # 30
        (7.118, 0.1966, None),
        (-0.7781, 0.0283, (1.62217, 62.7)),
        (-21.4474, d33, None),
        (5.1579, 0.1648, (1.94595, 18)),
        (-3.3661, d35, None),  # 35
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
