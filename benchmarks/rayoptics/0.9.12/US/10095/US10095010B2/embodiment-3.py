"""US10095010B2/embodiment-3: zoom lens, 18 elements, 8.3 to 99.6 mm, f/2.5 to 3.6. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d25, d28, d31
    1: (8.3, 2.5, 37.84, 0.62, 30.65, 12.42, 1.58, 9.9, 0.48),
    2: (44.51, 3.27, 9.45, 21.11, 10.16, 1.34, 11.49, 8.93, 2.62),
    3: (99.6, 3.6, 4.25, 29.89, 1.38, 2.52, 11.18, 10.19, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (19494.6, -1.32896e-05, -6.43513e-07, 6.18406e-10),
    11: (0.895614, -5.29842e-05, -8.12556e-07, 1.95377e-09),
    17: (-1.04648, 8.71995e-06, 3.45366e-08, 1.02665e-10),
    18: (-44.0946, 9.89401e-06, 5.73134e-08, -2.15226e-10),
}  # fmt: skip


def rows(d7, d15, d16, d25, d28, d31):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (129.873, 1.62, (1.9165, 31.6)),  # 1
        (40.556, 7.14, (1.497, 81.5)),
        (-4541.873, 0.17, None),
        (50.167, 3.92, (1.497, 81.5)),
        (379.118, 0.17, None),  # 5
        (43.475, 3.67, (1.76385, 48.5)),
        (229.615, d7, None),
        (344.738, 0.8, (1.83481, 42.7)),
        (11.0, 4.2, None),
        (-1131.597, 0.61, (1.58313, 59.5)),  # 10
        (27.191, 3.45, None),
        (-13.399, 0.6, (1.437, 95.1)),
        (-90.092, 0.14, None),
        (89.207, 1.9, (1.92286, 18.9)),
        (-61.798, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (16.682, 4.32, (1.58313, 59.4)),
        (-65.999, 3.47, None),
        (838.885, 0.63, (1.834, 37.2)),
        (19.683, 0.75, None),  # 20
        (29.127, 3.8, (1.437, 95.1)),
        (-23.217, 0.39, None),
        (19.352, 0.6, (1.95375, 32.3)),
        (13.784, 3.84, (1.48749, 70.2)),
        (-84.151, d25, None),  # 25
        (-296.19, 1.24, (1.84666, 23.9)),
        (-20.957, 0.82, (1.7859, 44.2)),
        (18.696, d28, None),
        (47.411, 4.05, (1.48749, 70.2)),
        (-18.173, 0.73, (2.00069, 25.5)),  # 30
        (-42.42, d31, None),
        (62.639, 3.24, (1.48749, 70.2)),
        (-28.992, 6.59, None),
        (0.0, 1.8, (1.51633, 64.1)),
        (0.0, 6.99, None),  # 35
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
