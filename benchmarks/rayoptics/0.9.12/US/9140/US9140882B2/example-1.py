"""US9140882B2/example-1: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.13. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27
    1: (4.05, 2.92177, 44.95413, 0.89999, 35.8552, 5.90788, 3.85699),
    2: (10.8, 3.69237, 20.71051, 15.66279, 15.78868, 6.09366, 10.8457),
    3: (27.0015, 4.52356, 8.51524, 33.38828, 7.97902, 5.49573, 18.96913),
    4: (68.8, 5.02635, 3.37359, 48.83598, 3.51541, 5.49573, 23.46913),
    5: (176.29999, 6.13185, 1.29406, 57.34782, 1.85, 30.46324, 3.00164),
}

ASPHERES = {  # surface: K, A4, A6
    16: (0.3074, -1.17642e-04, -1.10244e-06),
    17: (0.0, -2.52399e-05, 8.16603e-07),
    21: (-3.703, 8.76599e-05, 1.38455e-05),
    22: (9.0, 3.16349e-05, 1.36321e-05),
}  # fmt: skip


def rows(d7, d14, d24, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (203.3006, 1.8, (1.910822, 35.25)),  # 1
        (65.1862, 4.8, (1.49782, 82.57)),
        (-820.7729, 0.2, None),
        (78.2775, 3.1, (1.59319, 67.9)),
        (542.4719, 0.1, None),  # 5
        (46.5099, 3.4, (1.49782, 82.57)),
        (181.9339, d7, None),
        (133.0132, 1.1, (1.883, 40.66)),
        (7.6782, 4.55, None),
        (-29.9377, 0.9, (1.7725, 49.62)),  # 10
        (29.2422, 0.2, None),
        (15.4896, 4.4, (1.80518, 25.45)),
        (-14.1793, 1.0, (1.883, 40.66)),
        (142.5969, d14, None),
        (0.0, 0.75, None),  # 15: stop
        (9.8656, 2.4, (1.592014, 67.02)),
        (-99.2236, 0.2, None),
        (8.1763, 2.4, (1.49782, 82.57)),
        (-338.7212, 0.9, (1.834, 37.18)),
        (6.5839, 1.76, None),  # 20
        (14.4704, 1.7, (1.6935, 53.2)),
        (-101.46, 1.7137, None),
        (58.9827, 0.8, (1.83481, 42.73)),
        (21.3624, d24, None),
        (15.2939, 2.0, (1.48749, 70.32)),  # 25
        (-41.9992, 0.8, (1.801, 34.92)),
        (-1222.1037, d27, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.39, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 30
        (0.0, 0.53, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
