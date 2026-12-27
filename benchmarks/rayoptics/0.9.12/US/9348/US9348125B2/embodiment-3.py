"""US9348125B2/embodiment-3: zoom lens, 13 elements, 1 to 2.709 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d16, d21, d23, d25
    1: (1.0, 2.91421, 43.7626, 1.7146, 0.0921, 0.2195, 0.1858, 0.2335, 0.3363, 0.3133),
    2: (1.646, 2.91427, None, 0.7206, 0.1791, 0.2059, 0.1124, 0.1224, 0.3879, 0.8165),
    3: (2.7087, 2.91443, None, 0.04, 0.3223, 0.1351, 0.04, 0.1013, 0.6523, 1.2404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.39591e-01, 1.57113e-01, 6.10397e-02, -9.55628e-02),
    4: (0.0, -1.53839e-01, 1.48948e-01, 6.98606e-02, -1.3201e-01),
    15: (0.0, 4.91866e-02, -8.74159e-03, 0.0, 0.0),
    20: (0.0, -5.99569e-01, 1.18464e-02, -5.03098e-01, 3.39957e+00),
    22: (0.0, -4.1273e-01, 2.39373e-01, 0.0, 0.0),
    23: (0.0, -4.09324e-01, 5.41195e-01, 1.95838e-01, 8.81046e-01),
}  # fmt: skip


def rows(d6, d11, d13, d16, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.0148, 0.1002, (1.713, 53.9)),  # 1
        (1.121, 0.4471, None),
        (8.9183, 0.0801, (1.5176, 63.5)),
        (3.1158, 0.008, None),
        (2.4562, 0.1513, (1.84666, 23.8)),  # 5
        (4.6266, d6, None),
        (1.9438, 0.1625, (1.8042, 46.5)),
        (15.9533, 0.008, None),
        (1.2499, 0.0481, (1.68893, 31.2)),
        (0.7672, 0.488, (1.59282, 68.6)),  # 10
        (-5.0841, d11, None),
        (-3.0862, 0.0401, (1.71736, 29.5)),
        (6.8794, d13, None),
        (0.0, 0.0801, None),  # 14: stop
        (-4.5997, 0.0401, (1.5176, 63.5)),  # 15
        (1.6961, d16, None),
        (0.9088, 0.0321, (1.80518, 25.5)),
        (0.8097, 0.2107, (1.59282, 68.6)),
        (-3.429, 0.008, None),
        (3.5561, 0.0401, (1.5176, 63.5)),  # 20
        (16.1291, d21, None),
        (-4.1698, 0.0401, (1.80998, 40.9)),
        (1.3997, d23, None),
        (2.208, 0.1263, (1.84666, 23.8)),
        (6.2299, d25, None),  # 25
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
