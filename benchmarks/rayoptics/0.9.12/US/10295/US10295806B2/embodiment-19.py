"""US10295806B2/embodiment-19: zoom lens, 17 elements, 18.09 to 88.13 mm, f/3.77 to 4.12. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d20, d25, d29
    1: (18.09, 3.77, 39.29, 44.48, 0.94, 18.79, 5.93, 2.89),
    2: (37.67, 4.12, 21.45, 22.9, 8.35, 10.11, 4.43, 27.24),
    3: (88.13, 4.12, 9.53, 1.31, 24.67, 1.93, 9.22, 35.89),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (3.15206, 1.33089e-06, -3.38383e-10, 1.34709e-13),
    24: (0.865366, -3.98379e-06, -1.55066e-08, 2.49943e-11),
    25: (-134.843, 1.97851e-06, 8.22794e-09, 1.23339e-11),
}  # fmt: skip


def rows(d6, d13, d20, d25, d29):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.702, 2.53, (1.58313, 59.4)),  # 1
        (29.022, 22.73, None),
        (-89.939, 1.8, (1.801, 35)),
        (66.192, 0.17, None),
        (62.847, 5.68, (1.95906, 17.5)),  # 5
        (183.16, d6, None),
        (166.621, 1.66, (1.92286, 18.9)),
        (49.79, 5.06, (1.804, 46.6)),
        (-120.403, 0.17, None),
        (66.654, 3.93, (1.59522, 67.7)),  # 10
        (-195.409, 0.17, None),
        (45.207, 4.44, (1.497, 81.5)),
        (-786.17, d13, None),
        (0.0, 1.5, None),
        (-69.607, 0.81, (1.7725, 49.6)),  # 15
        (36.952, 2.32, None),
        (-39.631, 0.82, (1.816, 46.6)),
        (36.997, 2.84, (1.92286, 18.9)),
        (-190.184, 2.4, None),
        (0.0, d20, None),  # 20: stop
        (56.892, 0.91, (1.77377, 47.2)),
        (21.416, 5.84, (1.53775, 74.7)),
        (-55.593, 0.17, None),
        (28.671, 3.91, (1.4971, 81.6)),
        (-135.524, d25, None),  # 25
        (100.833, 3.59, (1.6779, 50.7)),
        (-42.974, 0.38, None),
        (-83.876, 0.97, (1.65412, 39.7)),
        (20.466, d29, None),
        (61.493, 6.38, (1.497, 81.5)),  # 30
        (-45.013, 0.17, None),
        (-56.595, 1.3, (1.8, 29.8)),
        (-142.912, 36.05, None),
        (0.0, 2.39, (1.51633, 64.1)),
        (0.0, 1.0, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
