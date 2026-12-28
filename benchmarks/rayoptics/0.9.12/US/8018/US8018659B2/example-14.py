"""US8018659B2/example-14: zoom lens, 13 elements, 6.072 to 29.955 mm, f/3.39 to 5.9. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d18, d20
    1: (6.07178, 3.3875, 37.7, 0.69477, 8.26624, 7.25378, 2.21643, 4.07132),
    2: (13.52809, 4.0537, 15.5, 5.06088, 3.90348, 5.35083, 3.17585, 5.06226),
    3: (29.95461, 5.9, 7.4, 7.57328, 1.38895, 1.19238, 10.84933, 1.49915),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0366, 2.31e-04, -2.3544e-06, 2.5544e-08, -1.1763e-10),
    3: (-0.03, -2.7534e-04, 3.1374e-06, -8.4181e-09, 0.0),
    4: (0.0011, -4.5516e-04, 9.802e-06, -8.5631e-09, 0.0),
    14: (-0.5838, -1.231e-04, -1.3763e-06, 2.1745e-07, 0.0),
    15: (-0.7838, 5.7429e-04, -1.3882e-05, 4.2336e-07, 0.0),
    19: (-1.0645, 5.9099e-04, -1.7414e-05, 3.6786e-07, 0.0),
}  # fmt: skip


def rows(d7, d12, d13, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-17.1748, 10.3, (2.14352, 17.77)),  # 1
        (0.0, 0.2, None),
        (16.7286, 2.3, (1.8061, 40.92)),
        (-53.668, 0.1, (1.63494, 23.22)),
        (3204.9577, 0.15, None),  # 5
        (14.7128, 1.6, (1.90366, 31.32)),
        (82.2131, d7, None),
        (-19840.0, 0.5, (1.83481, 42.71)),
        (11.0784, 1.6, None),
        (-9.121, 0.5, (1.72916, 54.68)),  # 10
        (13.2632, 1.2, (1.94595, 17.98)),
        (281.7281, d12, None),
        (0.0, d13, None),  # 13: stop
        (5.7953, 2.5, (1.83481, 42.71)),
        (-18.0769, 0.15, None),  # 15
        (11.1053, 1.7, (1.6968, 55.53)),
        (-16.671, 0.5, (2.00069, 25.46)),
        (3.7744, d18, None),
        (9.8539, 1.6, (1.5254, 56.25)),
        (37.3912, d20, None),  # 20
        (16.0798, 0.6, (2.0033, 28.27)),
        (5.636, 3.0, (1.51633, 64.14)),
        (-10.5926, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.5016, None),  # 25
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
