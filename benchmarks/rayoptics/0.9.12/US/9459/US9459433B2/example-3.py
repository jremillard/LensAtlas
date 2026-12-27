"""US9459433B2/example-3: zoom lens, 17 elements, 40.8 to 147 mm, f/2.87 to 2.89. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23, d25
    1: (40.8, 2.87, 15.405, 2.43384, 52.93963, 2.5, 16.655, 2.5945),
    2: (77.27, 2.88, None, 29.86322, 25.5103, 4.34373, 14.47684, 2.92887),
    3: (147.0, 2.89, None, 53.34817, 2.02524, 2.92989, 16.4746, 2.34509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.8598e-06, -3.7238e-09, 9.4799e-11, -4.0541e-13),
    14: (0.0, 1.2064e-05, -3.111e-09, 1.0016e-10, -4.2262e-13),
    23: (-0.6101, 3.5215e-06, 1.5005e-08, -2.5606e-11, 0.0),
    26: (-0.6856, -1.7892e-06, -3.4231e-09, -1.2749e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (134.664, 2.6, (1.7552, 27.51)),  # 1
        (82.0435, 7.96, (1.497, 81.61)),
        (-333.559, 0.15, None),
        (95.3759, 5.42, (1.43875, 94.93)),
        (729.5905, d5, None),  # 5
        (-286.6882, 3.65, (1.84666, 23.78)),
        (-57.0915, 1.6, (1.497, 81.61)),
        (33.0091, 2.71, (1.8, 29.84)),
        (41.9887, 4.69, None),
        (-48.8343, 1.5, (1.834, 37.16)),  # 10
        (254.9157, d11, None),
        (0.0, 1.7, None),  # 12: stop
        (37.0537, 5.61, (1.497, 81.61)),
        (-95.8319, 6.21, None),
        (54.3079, 1.5, (1.7847, 26.29)),  # 15
        (29.1473, 7.07, (1.497, 81.61)),
        (-38.8564, 0.15, None),
        (172.9014, 2.97, (1.59282, 68.63)),
        (-94.377, 1.3, (1.64769, 33.79)),
        (-153.0318, d20, None),  # 20
        (0.0, 2.15, (1.92286, 18.9)),
        (-70.3479, 1.0, (1.7432, 49.29)),
        (20.9142, d23, None),
        (-180.0, 1.0, (1.5927, 35.31)),
        (29.1856, d25, None),  # 25
        (29.2737, 9.34, (1.8061, 40.88)),
        (-21.1546, 1.3, (1.64769, 33.79)),
        (1113.5701, 24.7578, None),
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 0.8, None),  # 30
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
