"""US10018814B2/example-5: zoom lens, 21 elements, 24.7 to 82.45 mm, f/2.88 to 4.18. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d35
    1: (24.7, 2.88, 41.2, 1.5, 23.482, 8.585, 2.028, 1.5),
    2: (49.5, 3.77, None, 12.508, 6.573, 7.859, 8.415, 12.088),
    3: (82.45, 4.18, None, 29.852, 1.5, 8.614, 8.819, 19.873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.67375e-06, -1.6756e-08, 4.54335e-11, -1.18164e-13, 1.4721e-16),
    14: (0.0, -7.51479e-06, -1.04712e-08, -4.76282e-11, 0.0, 0.0),
    15: (0.0, -8.622e-06, -1.80573e-09, -3.76827e-12, 0.0, 0.0),
    31: (0.0, 2.00569e-07, -8.00922e-09, 2.97959e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (295.45596, 2.0, (1.92286, 20.9)),  # 1
        (110.24643, 5.87, (1.59319, 67.9)),
        (-762.56799, 0.1, None),
        (52.19538, 5.859, (1.755, 52.3)),
        (144.16926, d5, None),  # 5
        (109.99857, 0.1, (1.56093, 36.6)),
        (103.82935, 1.25, (1.83481, 42.7)),
        (15.13651, 9.424, None),
        (-34.78713, 1.0, (1.804, 46.6)),
        (-503.06886, 0.819, None),  # 10
        (2775.0608, 5.758, (1.80809, 22.7)),
        (-23.63444, 0.718, None),
        (-20.84765, 1.2, (1.88202, 37.2)),
        (-39.84738, d14, None),
        (82.51823, 2.198, (1.72903, 54)),  # 15
        (-285.57791, 1.186, None),
        (0.0, 1.0, None),  # 17: stop
        (32.1565, 1.0, (1.71999, 50.3)),
        (19.37917, 5.884, (1.49782, 82.6)),
        (-409.37679, 0.249, None),  # 20
        (41.07452, 4.188, (1.48749, 70.3)),
        (-76.88713, 0.1, None),
        (74.6643, 4.688, (1.95, 29.4)),
        (-29.06368, 1.0, (1.79504, 28.7)),
        (18.99382, d25, None),  # 25
        (41.64101, 5.232, (1.58313, 59.4)),
        (-21.80056, 1.0, (1.79504, 28.7)),
        (-43.03347, d28, None),
        (-68.65494, 3.317, (1.84666, 23.8)),
        (-21.63496, 1.0, (1.76801, 49.2)),  # 30
        (37.94747, 3.255, None),
        (35.65453, 9.755, (1.49782, 82.6)),
        (-23.00928, 3.31, None),
        (-21.30043, 1.35, (1.90366, 31.3)),
        (-68.20008, d35, None),  # 35
        (90.55364, 4.191, (1.755, 52.3)),
        (-30469.893, 18.0, None),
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
