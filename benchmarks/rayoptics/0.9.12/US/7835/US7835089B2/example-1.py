"""US7835089B2/example-1: zoom lens, 12 elements, 5.152 to 24.237 mm, f/4.08 to 6.01. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d17, d20, d23, d27
    1: (5.15198, 4.07957, 40.1743, 0.5, 8.95013, 8.46078, 1.0, 6.37908, 0.599821),
    2: (10.14958, 4.49619, None, 5.12487, 4.32527, 5.49176, 2.03367, 8.31442, 0.599237),
    3: (24.23663, 6.0103, None, 8.85015, 0.59999, 1.0, 1.80337, 13.03648, 0.597851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -8.0874e-05, -1.6496e-07, -3.1535e-09),
    6: (0.0, 3.5491e-05, 8.3904e-08, -3.9533e-09),
    8: (0.0, -4.9415e-04, -2.3768e-06, -2.0385e-07),
    14: (0.0, 6.5273e-05, -9.4028e-07, 0.0),
    18: (-0.9008, -1.0921e-04, 3.9691e-06, 0.0),
}  # fmt: skip


def rows(d6, d11, d17, d20, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.7315, 0.7, (1.92286, 20.88)),  # 1
        (9.0107, 2.68, None),
        (0.0, 8.4, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (13.449, 2.55, (1.6935, 53.22)),  # 5
        (-16.9884, d6, None),
        (-33.2204, 0.7, (1.76546, 46.73)),
        (6.2472, 1.0, None),
        (-15.7537, 0.5, (1.882997, 40.76)),
        (8.3323, 1.8, (1.92286, 20.88)),  # 10
        (-36.3999, d11, None),
        (0.0, 0.3, None),  # 12: stop
        (8.0796, 1.3, (1.6935, 53.22)),
        (-36.4376, 0.1, None),
        (6.9367, 1.55, (1.518229, 58.93)),  # 15
        (-11.636, 0.4, (1.882997, 40.76)),
        (7.2546, d17, None),
        (14.5309, 3.45, (1.6935, 53.22)),
        (-5.5042, 0.65, (1.903658, 31.31)),
        (-10.6985, d20, None),  # 20
        (17.0925, 2.6, (1.603001, 65.44)),
        (-7.5018, 0.5, (1.834, 37.16)),
        (16.56, d23, None),
        (0.0, 0.21, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
        (0.0, 0.5, (1.51633, 64.14)),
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
