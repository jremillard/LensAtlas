"""US9904042B2/embodiment-3: zoom lens, 13 elements, 3.71 to 207.799 mm, f/2.9 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27, d29
    1: (3.71, 2.90055, 47.5795, 0.7, 37.9693, 1.3, 3.8687, 2.0, 5.8731, 0.869122),
    2: (27.7631, 5.14453, None, 38.0, 8.0576, 19.4149, 5.0, 2.3, 2.0955, 0.893808),
    3: (207.7995, 6.09905, None, 68.0438, 1.5, 9.4993, 16.4666, 16.0, 1.0, 0.814887),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.00449e-04, 4.14158e-06, -1.1309e-07, 7.71897e-10),
    10: (0.0, 8.3484e-05, 1.96741e-06, -8.66211e-08, 7.18477e-10),
    14: (-1.68898, 1.02874e-04, 1.69686e-07, 2.74156e-08, -6.65038e-10),
    15: (0.0, 1.24422e-04, -1.58596e-07, 2.3256e-08, -6.94722e-10),
    22: (0.0, 1.51005e-05, 6.06276e-07, -1.0949e-09, -1.37441e-10),
    26: (0.0, -5.46739e-04, 4.53405e-05, -2.04305e-06, 4.00236e-08),
    27: (0.0, -3.92063e-04, 5.70284e-05, -2.4864e-06, 4.66694e-08),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (101.0466, 1.7, (1.8061, 33.3)),  # 1
        (50.2984, 0.01, (1.56732, 42.8)),
        (50.2984, 4.5989, (1.497, 81.6)),
        (-915.7743, 0.2, None),
        (47.5736, 3.3584, (1.59282, 68.6)),  # 5
        (151.3044, d6, None),
        (90.0269, 1.0, (1.8042, 46.5)),
        (8.4106, 5.9603, None),
        (-13.6797, 0.7, (1.772, 50)),
        (39.2994, 0.2, None),  # 10
        (27.4655, 2.0283, (1.94595, 18)),
        (-61.8872, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (11.7192, 2.9654, (1.60602, 57.4)),
        (-36.4588, 2.184, None),  # 15
        (26.1999, 1.7938, (1.497, 81.6)),
        (-28.2922, 0.01, (1.56732, 42.8)),
        (-28.2922, 0.5, (1.8061, 33.3)),
        (10.2598, 1.7532, None),
        (16.7628, 3.1006, (1.497, 81.6)),  # 20
        (-13.3924, d21, None),
        (25.3706, 0.5, (1.497, 81.6)),
        (15.8278, d23, None),
        (-13.0936, 0.5, (1.497, 81.6)),
        (-63.2492, d25, None),  # 25
        (26.8417, 2.2819, (1.5441, 56.1)),
        (-12.2303, d27, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d29, None),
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
