"""US8824059B2/table-5: zoom lens, 9 elements, 5.14 to 14.74 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.0, 6.497, 21.017, 9.095, 0.52894),
    2: (10.0, 3.7, 25.5, 5.02, 6.322, 14.874, 0.528637),
    3: (14.74, 4.6, 17.7, 4.786, 1.248, 20.293, 0.528543),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.579e-05, -4.421e-07, -6.869e-10),
    11: (0.0, -7.645e-05, -1.958e-06, 0.0),
    12: (0.0, 4.118e-04, -1.118e-05, 2.984e-07),
    16: (0.0, 6.414e-04, -2.244e-05, 0.0),
    17: (0.0, 7.262e-04, 2.979e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.338, 1.637, (1.7725, 49.6)),  # 1
        (17.683, 0.2, (1.52972, 42.7)),
        (13.647, 1.2, None),
        (22.448, 1.1, (1.804, 46.6)),
        (11.991, 2.493, None),  # 5
        (95.478, 1.1, (1.6968, 55.5)),
        (10.0, d7, None),
        (18.21, 2.333, (1.84666, 23.8)),
        (47.461, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.409, 5.525, (1.49507, 82.1)),
        (-41.77, 0.236, None),
        (15.675, 2.146, (1.497, 81.6)),
        (-14.431, 2.02, (1.834, 37.3)),
        (9.637, 0.34, None),  # 15
        (14.107, 1.968, (1.54939, 62.3)),
        (-19.604, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 20
        (0.0, d21, None),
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
