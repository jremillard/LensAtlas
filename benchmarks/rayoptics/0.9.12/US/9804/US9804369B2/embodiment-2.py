"""US9804369B2/embodiment-2: zoom lens, 12 elements, 5.62 to 129.22 mm, f/1.65 to 3.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d20, d23
    1: (5.62, 1.65, 38.68, 0.6, 34.95, 6.71, 10.89, 9.47),
    2: (45.7, 3.17, 5.62, 28.41, 7.14, 3.64, 6.54, 16.87),
    3: (129.22, 3.5, 1.99, 34.52, 1.04, 1.0, 20.03, 6.04),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    17: (-0.95739, 1.37191e-05, 0.0, 9.43502e-07, 0.0, 8.8144e-09, 0.0),
    18: (-15.0396, 2.99426e-05, 0.0, 2.20054e-06, 0.0, -4.82016e-09, 0.0),
    21: (-0.24887, 0.0, -4.40444e-06, 0.0, 7.36682e-09, 0.0, 5.76115e-10),
}  # fmt: skip


def rows(d7, d15, d16, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.044, 1.7, (1.85478, 24.8)),  # 1
        (44.859, 8.08, (1.497, 81.5)),
        (445.709, 0.21, None),
        (45.918, 5.07, (1.497, 81.5)),
        (210.585, 0.14, None),  # 5
        (41.227, 3.17, (1.6968, 55.5)),
        (88.862, d7, None),
        (125.485, 0.7, (1.95375, 32.3)),
        (9.448, 3.33, None),
        (66.994, 0.6, (1.83481, 42.7)),  # 10
        (19.181, 2.69, None),
        (-20.299, 0.6, (1.83481, 42.7)),
        (3199.02, 0.15, None),
        (33.079, 2.16, (1.95906, 17.5)),
        (-46.222, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (12.189, 5.17, (1.58313, 59.5)),
        (-50.49, 2.45, None),
        (19.252, 0.7, (2.00069, 25.5)),
        (10.749, d20, None),  # 20
        (18.657, 4.0, (1.55332, 71.7)),
        (-13.126, 0.7, (2.00069, 25.5)),
        (-21.373, d23, None),
        (0.0, 2.08, (1.515, 70)),
        (0.0, 3.8, None),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
