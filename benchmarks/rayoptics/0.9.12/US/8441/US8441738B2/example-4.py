"""US8441738B2/example-4: zoom lens, 20 elements, 28.21 to 131.85 mm, f/4.12 to 5.77. RayOptics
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
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d18, d19, d25, d30, d35
    1: (28.21, 4.12, 37.48, 1.38, 19.89, 13.42, 1.18, 10.1, 55.79),
    2: (56.11, 4.89, 21.09, 20.4, 12.3, 6.05, 5.7, 5.58, 70.4),
    3: (131.85, 5.77, 9.32, 42.67, 4.61, 2.69, 10.25, 1.01, 82.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-28.5174, -1.81277e-06, 2.28762e-09, -3.85154e-12, 2.83005e-15, 9.55612e-19),
    32: (-1.70012, -1.61311e-06, 3.66797e-10, 7.38365e-12, -1.54765e-14, 8.38691e-18),
}  # fmt: skip


def rows(d7, d18, d19, d25, d30, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (316.753, 2.24, (1.80518, 25.4)),  # 1
        (130.44, 13.29, (1.56907, 71.3)),
        (-9313.789, 0.19, None),
        (98.992, 8.96, (1.43875, 94.9)),
        (633.886, 0.19, None),  # 5
        (58.633, 9.54, (1.43875, 94.9)),
        (163.605, d7, None),
        (157.406, 1.92, (1.59282, 68.6)),
        (18.953, 7.74, None),
        (258.048, 1.12, (1.59282, 68.6)),  # 10
        (32.714, 0.32, (1.61937, 19.2)),
        (25.247, 3.55, None),
        (316.365, 1.28, (1.72916, 54.7)),
        (34.154, 0.24, None),
        (25.467, 7.75, (1.80809, 22.8)),  # 15
        (219.163, 0.63, None),
        (-244.972, 1.6, (1.72916, 54.7)),
        (143.56, d18, None),
        (0.0, d19, None),  # 19: stop
        (38.552, 1.28, (1.9027, 31)),  # 20
        (30.234, 4.16, (1.45, 70.2)),
        (-194.073, 0.24, None),
        (72.417, 6.88, (1.56963, 70)),
        (-18.959, 1.44, (1.86687, 40)),
        (-33.16, d25, None),  # 25
        (-88.262, 4.22, (1.84666, 23.8)),
        (-32.635, 1.28, (1.762, 40.1)),
        (175.443, 13.92, None),
        (-45.452, 1.92, (1.60311, 60.6)),
        (-161.238, d30, None),  # 30
        (203.416, 9.24, (1.43875, 94.9)),
        (-37.372, 0.19, None),
        (63.849, 13.54, (1.43875, 94.9)),
        (-40.25, 3.36, (1.7495, 35.3)),
        (-113.706, d35, None),  # 35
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
