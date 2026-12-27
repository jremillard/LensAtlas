"""US8576492B2/embodiment-5: zoom lens, 14 elements, 4.45 to 49.086 mm, f/3.44 to 6.14. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.45, 3.44052, 43.9176, 0.3, 16.7821, 2.671, 3.3714, 0.490748),
    2: (15.0214, 4.8331, None, 8.215, 5.2667, 8.4157, 2.7502, 0.501911),
    3: (49.0864, 6.13613, None, 17.49, 0.884, 11.0757, 4.6374, 0.458657),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -3.18533e-04, 3.55924e-05, -1.01356e-06, 9.22264e-09, 0.0, 0.0, 0.0),
    8: (0.0, -5.37324e-04, -2.34009e-05, 1.04166e-05, -9.38688e-07, 4.07741e-08, 1.5754e-11, -3.87512e-11),
    14: (0.0, -6.22701e-04, -5.86876e-06, -4.35896e-06, 5.04985e-07, -3.59114e-08, 0.0, 0.0),
    15: (0.0, 2.35682e-04, -9.86043e-06, -1.51818e-06, 8.50833e-08, -1.43231e-08, 0.0, 0.0),
    24: (0.0, 6.44821e-05, 2.92458e-06, -2.26083e-06, 8.03181e-08, -1.32337e-09, 0.0, 0.0),
    25: (0.0, 4.83691e-04, -3.72234e-05, -1.14449e-06, 3.63588e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.5056, 0.75, (1.84666, 23.8)),  # 1
        (20.3002, 0.01, (1.56732, 42.8)),
        (20.3002, 2.2895, (1.497, 81.6)),
        (162.761, 0.15, None),
        (20.7155, 1.6235, (1.618, 63.4)),  # 5
        (79.6074, d6, None),
        (90.1247, 0.3, (1.8047, 41)),
        (5.011, 3.457, None),
        (-8.0588, 0.3, (1.7725, 49.6)),
        (-85.8826, 0.3357, None),  # 10
        (31.5291, 1.0895, (1.94595, 18)),
        (-31.5291, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (5.7108, 1.99, (1.58332, 59.1)),
        (-17.526, 0.7001, None),  # 15
        (8.4261, 1.2609, (1.5168, 64.2)),
        (-71.9027, 0.01, (1.56732, 42.8)),
        (-71.9027, 0.3, (1.90366, 31.3)),
        (4.6885, 0.3531, None),
        (7.7965, 1.2528, (1.5431, 56)),  # 20
        (-21.7003, d21, None),
        (48.8855, 0.3, (1.83481, 42.7)),
        (8.0819, d23, None),
        (8.0343, 2.135, (1.5431, 56)),
        (-166.6667, 2.7367, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
