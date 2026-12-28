"""US7006302B2/example-3: zoom lens, 8 elements, 38.818 to 144.801 mm, f/6 to 13.2. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (38.818, 6.0, 28.3, 5.23, 10.24, 8.12),
    2: (75.5, 9.0, 15.49, 12.7, 5.28, 24.51),
    3: (144.801, 13.2, 8.37, 19.45, 1.5, 51.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -3.55187e-05, 1.71517e-06, -3.69501e-08, 4.85472e-09),
    12: (0.0, 6.82308e-05, 2.47951e-06, -1.46156e-07, 6.0216e-09),
    13: (0.0, -3.09657e-05, -1.40319e-06, -9.80829e-09, 1.77581e-10),
    14: (0.0, -1.66743e-04, -1.34209e-06, -5.80797e-09, -1.58937e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-23.27, 1.2, (1.84666, 23.78)),  # 1
        (-30.392, 0.2, None),
        (22.651, 3.32, (1.497, 81.54)),
        (-111.105, d4, None),
        (0.0, 1.61, None),  # 5: stop
        (-28.916, 1.1, (1.84666, 23.78)),
        (-1917.404, 0.54, None),
        (27.241, 3.34, (1.62588, 35.7)),
        (-6.497, 1.1, (1.788, 47.37)),
        (41.867, 0.4, None),  # 10
        (28.0, 3.47, (1.58313, 59.38)),
        (-10.397, d12, None),
        (-62.176, 3.1, (1.52542, 55.78)),
        (-104.442, 2.54, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (-644.993, d16, None),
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
