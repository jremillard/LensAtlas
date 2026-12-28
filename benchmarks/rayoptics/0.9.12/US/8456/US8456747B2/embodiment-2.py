"""US8456747B2/embodiment-2: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 0.66, 43.09, 5.55),
    2: (16.24, 1.9, 18.71, 19.17, 1.44, 22.36, 7.82),
    3: (32.98, 1.9, 9.47, 31.33, 0.65, 9.22, 9.61),
    4: (56.07, 1.9, 5.6, 37.41, 0.66, 3.93, 8.8),
    5: (136.0, 2.5, 2.32, 43.48, 0.66, 5.56, 1.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (253.619, 1.18483e-05, -1.376e-08, -3.90531e-11, -1.97015e-13),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-164.056, 2.2, (1.801, 35)),  # 1
        (131.705, 4.04, None),
        (189.822, 2.2, (1.84666, 23.8)),
        (90.749, 11.33, (1.43875, 95)),
        (-202.86, 0.5, None),  # 5
        (155.89, 9.78, (1.43387, 95.1)),
        (-123.905, 5.11, None),
        (101.141, 9.94, (1.72916, 54.7)),
        (-342.096, 0.15, None),
        (56.047, 5.55, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (231.76, 1.0, (1.83481, 42.7)),
        (13.826, 5.12, None),
        (-59.648, 5.03, (1.80809, 22.8)),
        (-13.341, 0.75, (1.83481, 42.7)),  # 15
        (36.812, d16, None),
        (24.201, 5.76, (1.60342, 38)),
        (-21.031, 1.0, None),
        (-17.399, 0.75, (1.83481, 42.7)),
        (-52.047, d20, None),  # 20
        (-24.514, 0.75, (1.755, 52.3)),
        (45.059, 2.75, (1.84666, 23.8)),
        (-378.512, d23, None),
        (0.0, 1.34, None),  # 24: stop
        (846.116, 4.51, (1.67003, 47.2)),  # 25
        (-32.916, 0.2, None),
        (51.557, 3.71, (1.48749, 70.2)),
        (-664.151, 0.15, None),
        (90.425, 5.79, (1.50127, 56.5)),
        (-32.267, 1.2, (1.883, 40.8)),  # 30
        (-471.83, 33.0, None),
        (64.432, 5.22, (1.497, 81.5)),
        (-43.149, 0.5, None),
        (-138.707, 1.4, (1.834, 37.2)),
        (27.24, 5.2, (1.48749, 70.2)),  # 35
        (-366.027, 2.12, None),
        (50.056, 7.49, (1.50127, 56.5)),
        (-25.415, 1.4, (1.883, 40.8)),
        (-120.075, 1.32, None),
        (48.467, 4.97, (1.51742, 52.4)),  # 40
        (-69.886, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 7.95, None),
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
