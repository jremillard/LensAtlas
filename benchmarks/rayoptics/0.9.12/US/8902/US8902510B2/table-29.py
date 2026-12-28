"""US8902510B2/table-29: zoom lens, 9 elements, 5.14 to 14.86 mm, f/2.8 to 4.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d17, d21
    1: (5.14, 2.8, 46.0, 22.178, 7.461, 0.529372),
    2: (10.01, 3.7, 25.4, 6.634, 12.94, 0.5288),
    3: (14.86, 4.5, 17.5, 1.277, 18.4, 0.527103),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.795e-05, -1.683e-07, -4.214e-09),
    11: (0.0, -7.397e-05, -3.595e-07, 0.0),
    12: (0.0, 3.652e-04, -5.995e-06, 2.598e-07),
    16: (0.0, 5.956e-04, -1.834e-05, 0.0),
    17: (0.0, 6.814e-04, 1.502e-06, 0.0),
}  # fmt: skip


def rows(d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.697, 1.637, (1.7725, 49.6)),  # 1
        (14.523, 0.2, (1.52972, 42.7)),
        (12.085, 0.48, None),
        (14.171, 1.2, (1.8042, 46.5)),
        (8.837, 3.906, None),  # 5
        (-291.177, 1.2, (1.7725, 49.6)),
        (12.932, 3.973, None),
        (19.885, 2.37, (1.84666, 23.8)),
        (76.387, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.72, 5.675, (1.497, 81.6)),
        (-35.514, 0.286, None),
        (13.352, 2.597, (1.497, 81.6)),
        (-14.63, 2.02, (1.834, 37.3)),
        (9.41, 0.413, None),  # 15
        (15.972, 1.856, (1.55332, 71.7)),
        (-20.979, d17, None),
        (0.0, 0.55, (1.51633, 64.1)),
        (0.0, 2.02, None),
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
