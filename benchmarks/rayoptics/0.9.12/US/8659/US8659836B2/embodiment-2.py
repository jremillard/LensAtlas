"""US8659836B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
    1: (14.4901, 3.64076, 40.6357, 15.912, 3.2454, 5.8772, 14.199361),
    2: (24.2341, 5.30527, None, 6.4096, 7.488, 7.2771, 14.199328),
    3: (40.5302, 5.82452, None, 0.6, 14.3989, 8.8806, 14.198705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 6.26882e-07, 0.0, 0.0),
    2: (0.0, -2.47547e-05, -1.64327e-08, 1.05474e-08, 8.38196e-12),
    3: (0.0, -1.78469e-05, 4.41019e-07, 1.82468e-08, -1.91455e-10),
    4: (0.0, 0.0, 1.21046e-06, 0.0, 0.0),
    7: (0.0, -3.67035e-05, -5.94349e-07, 2.45494e-08, -2.33458e-09),
    8: (0.0, 5.44152e-05, -8.15313e-07, 1.64795e-08, -2.33158e-09),
    15: (0.0, -2.69217e-04, 1.25948e-08, -1.18318e-08, 7.53838e-10),
    16: (0.0, -2.56635e-04, -2.92627e-06, 0.0, 0.0),
    17: (0.0, 4.68375e-05, -1.22112e-07, 0.0, 0.0),
    18: (0.0, -8.52266e-06, 3.86937e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.944, 0.8, (1.854, 40.4)),  # 1
        (9.1866, 5.457, None),
        (-16.5656, 0.6, (1.587, 59.6)),
        (77.7732, 0.2, None),
        (18.2066, 1.1876, (2.00272, 19.3)),  # 5
        (27.7081, d6, None),
        (11.6323, 1.8726, (1.7555, 45.6)),
        (109.1373, 1.1108, None),
        (0.0, 2.0, None),  # 9: stop
        (20.7438, 0.4, (1.90366, 31.3)),  # 10
        (7.4926, 2.9176, (1.497, 81.6)),
        (-28.9866, 0.5, None),
        (29.3626, 1.3, (1.56732, 42.8)),
        (-117.0741, d14, None),
        (39.8674, 0.4, (1.81, 41)),  # 15
        (9.102, d16, None),
        (62.2722, 3.5897, (1.7555, 45.6)),
        (-36.3438, d18, None),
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
