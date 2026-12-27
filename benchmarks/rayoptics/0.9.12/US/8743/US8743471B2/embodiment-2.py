"""US8743471B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. RayOptics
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
    1: (14.4902, 3.64036, 40.6173, 15.8506, 1.6, 6.3496, 14.198938),
    2: (24.2342, 5.30465, None, 6.4043, 5.8476, 7.7741, 14.198319),
    3: (40.53, 5.82411, None, 0.6, 12.8283, 9.2548, 14.196598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0, 4.49146e-06, -5.78548e-08, 3.29283e-10),
    2: (0.0, -4.40117e-05, 5.55705e-06, -2.86645e-08, 1.41009e-10),
    5: (0.0, -1e-04, -1.84082e-06, 7.28946e-08, -1.92707e-09),
    6: (0.0, -7.07949e-05, -1.9396e-06, 5.86689e-08, -1.61052e-09),
    7: (0.0, -3.58808e-05, 7.28129e-07, -4.8433e-08, 5.9657e-10),
    8: (0.0, 6.28061e-05, 4.75342e-07, -4.77253e-08, 6.26358e-10),
    15: (0.0, 0.0, 1.09067e-05, -9.35642e-07, 2.15638e-08),
    16: (0.0, 1.59365e-05, 1.08746e-05, -9.68109e-07, 2.12985e-08),
    17: (0.0, -3.90197e-06, 5.69879e-07, -2.60874e-09, -3.41674e-11),
    18: (0.0, -2.34267e-05, 2.11276e-07, 3.97936e-09, -6.65429e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (20.9706, 0.8, (1.88202, 37.2)),  # 1
        (10.3498, 5.4388, None),
        (-14.5889, 0.5, (1.59282, 68.6)),
        (-1000.0, 0.2, None),
        (19.2722, 1.0438, (2.10205, 16.8)),  # 5
        (28.8604, d6, None),
        (12.3348, 2.0067, (1.772, 50)),
        (-204.7911, 1.0, None),
        (0.0, 2.0, None),  # 9: stop
        (22.8152, 0.4, (1.90366, 31.3)),  # 10
        (7.4693, 3.4229, (1.497, 81.6)),
        (-21.6508, 1.642, None),
        (41.2319, 1.2, (1.56732, 42.8)),
        (-628.0081, d14, None),
        (-1000.0, 0.4, (1.772, 50)),  # 15
        (11.6087, d16, None),
        (49.4908, 3.2154, (1.772, 50)),
        (-48.6027, d18, None),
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
