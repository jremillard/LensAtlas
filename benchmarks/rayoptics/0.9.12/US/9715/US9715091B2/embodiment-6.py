"""US9715091B2/embodiment-6: zoom lens, 26 elements, 9 to 1080 mm, f/1.8 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d28, d51
    1: (9.0, 1.8, 31.43, 2.67, 286.72, 1.5, 3.0, 11.977549),
    2: (90.0, 1.8, 3.5, 148.22, 107.71, 14.45, 23.51, 11.979448),
    3: (1080.0, 5.6, 0.29, 194.19, 1.98, 13.5, 84.22, 12.029532),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-4155620.0, 1.19348e-06, -1.02612e-10, 3.61444e-13),
    19: (-5.14987, -1.42395e-07, 3.56009e-11, -2.80215e-15),
    25: (2.56737, -8.50439e-08, -3.35634e-11, 1.62886e-15),
}  # fmt: skip


def rows(d10, d17, d24, d28, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18038.086, 6.0, (1.834, 37.2)),  # 1
        (342.554, 2.21, None),
        (347.445, 27.44, (1.43387, 95.1)),
        (-499.176, 26.19, None),
        (325.077, 17.73, (1.43387, 95.1)),  # 5
        (5634.881, 0.25, None),
        (258.904, 20.76, (1.43387, 95.1)),
        (4202.299, 1.2, None),
        (210.198, 14.0, (1.497, 81.5)),
        (414.167, d10, None),  # 10
        (17543.108, 2.2, (2.0033, 28.3)),
        (92.815, 6.86, None),
        (-108.038, 1.4, (1.883, 40.8)),
        (50.682, 7.4, (1.95906, 17.5)),
        (-221.45, 3.18, None),  # 15
        (-62.429, 1.6, (1.755, 52.3)),
        (82.841, d17, None),
        (164.117, 12.68, (1.5924, 68.3)),
        (-122.176, 0.5, None),
        (121.814, 7.68, (1.59282, 68.6)),  # 20
        (606.634, 0.2, None),
        (122.771, 2.5, (1.84666, 23.8)),
        (63.969, 14.11, (1.43875, 94.9)),
        (3015.157, d24, None),
        (171.034, 3.5, (1.6668, 33)),  # 25
        (95.139, 0.21, None),
        (98.146, 9.36, (1.64, 60.1)),
        (-675.791, d28, None),
        (0.0, 3.31, None),  # 29: stop
        (-81.931, 1.4, (1.816, 46.6)),  # 30
        (33.583, 0.2, None),
        (33.682, 6.02, (1.80809, 22.8)),
        (3707.619, 5.24, None),
        (-84.153, 1.4, (1.883, 40.8)),
        (555.793, 27.73, None),  # 35
        (-177.582, 1.8, (1.755, 52.3)),
        (108.778, 2.84, (1.84666, 23.8)),
        (97.497, 3.03, None),
        (1212.081, 6.79, (1.48749, 70.2)),
        (-38.48, 0.2, None),  # 40
        (-348.818, 1.6, (1.883, 40.8)),
        (48.776, 8.71, (1.497, 81.5)),
        (-53.62, 0.2, None),
        (1020.319, 8.29, (1.56732, 42.8)),
        (-31.299, 1.6, (1.883, 40.8)),  # 45
        (-85.99, 0.2, None),
        (82.479, 7.89, (1.48749, 70.2)),
        (-48.408, 14.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 50
        (0.0, d51, None),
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
