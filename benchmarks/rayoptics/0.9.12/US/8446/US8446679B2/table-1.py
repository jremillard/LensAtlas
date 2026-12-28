"""US8446679B2/table-1: zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 16.072, 5.471, 3.003, 3.000644),
    2: (28.01, 4.9, 28.2, 10.253, 3.178, 13.049, 3.002204),
    3: (53.0, 6.7, 15.1, 2.0, 1.354, 34.774, 3.005408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -3.003e-05, 5.68e-07, 6.042e-09),
    10: (0.0, 1.112e-04, 3.802e-07, 8.883e-09),
    11: (0.0, 5.288e-05, -4.674e-08, 0.0),
    13: (0.0, 1.021e-04, 2.72e-06, -6.838e-09),
    14: (0.0, 5.377e-05, 1.964e-06, 6.335e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1334.671, 1.2, (1.618, 63.4)),  # 1
        (12.871, 3.3, None),
        (16.395, 2.2, (1.84666, 23.8)),
        (25.167, d4, None),
        (0.0, 1.0, None),  # 5: stop
        (14.14, 4.215, (1.497, 81.6)),
        (-15.047, 1.1, (1.90366, 31.3)),
        (-75.813, 2.834, None),
        (29.029, 3.823, (1.59201, 67)),
        (-17.34, d10, None),  # 10
        (-104.029, 1.5, (1.52538, 56.3)),
        (25.683, 1.215, None),
        (-54.738, 2.36, (1.63548, 23.9)),
        (-28.914, 4.225, None),
        (-8.87, 1.2, (1.58913, 61.2)),  # 15
        (-19.156, d16, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d18, None),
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
