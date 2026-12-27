"""US8325425B2/table-11: zoom lens, 8 elements, 6.8 to 44.537 mm, f/3.43 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.7999, 3.42679, 32.0408, 0.6, 15.4165, 2.4448, 7.8846, 0.509492),
    2: (17.3217, 4.00985, None, 10.9391, 5.6233, 3.4802, 10.0448, 0.511767),
    3: (44.5372, 4.56886, None, 21.3625, 1.3, 12.6158, 3.1939, 0.52008),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.96399e-06, 8.3879e-10, 0.0, 0.0),
    4: (0.0, 2.08635e-05, 4.82445e-07, 0.0, 0.0),
    5: (-2.72794, 2.05037e-03, -3.37206e-05, 8.72404e-07, -5.23638e-09),
    9: (-0.461942, 1.03075e-04, 2.43831e-05, -4.51015e-06, 4.15499e-07),
    14: (0.0, 2.82102e-05, 3.05454e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.01411, 0.8, (2.14422, 17.5)),  # 1
        (16.76615, 2.5, (1.8208, 42.7)),
        (101.4276, d3, None),
        (-71.58793, 1.0, (1.85976, 40.6)),
        (5.13092, 1.0957, None),  # 5
        (7.40182, 1.7, (2.0017, 20.6)),
        (14.3527, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.80218, 2.1, (1.77377, 47.2)),
        (9.87535, 0.8, (1.92286, 20.9)),  # 10
        (4.30138, 0.5, None),
        (11.64846, 1.5, (1.8042, 46.5)),
        (-48.27259, d13, None),
        (19.51788, 1.3, (1.8042, 46.5)),
        (-601.2167, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
