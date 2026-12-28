"""US9715090B2/embodiment-6: zoom lens, 17 elements, 4.29 to 146.39 mm, f/1.65 to 5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d15, d22, d27
    1: (4.29, 1.65, 34.94, 0.6, 29.6, 5.88, 4.29),
    2: (59.58, 4.58, 2.88, 25.78, 4.42, 2.01, 8.16),
    3: (146.39, 5.0, 1.17, 29.21, 0.99, 9.67, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.39995e-05, 6.36518e-08, 9.11597e-10, -6.90885e-12),
    18: (0.0, 8.91588e-06, 2.52342e-07, 0.0, 0.0),
    23: (0.0, -1.25889e-04, 7.07707e-07, -1.12887e-08, 1.35577e-10),
}  # fmt: skip


def rows(d7, d15, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.53, 1.3, (2.00069, 25.5)),  # 1
        (33.828, 5.14, (1.43875, 94.9)),
        (508.759, 0.1, None),
        (39.119, 2.88, (1.497, 81.5)),
        (115.074, 0.1, None),  # 5
        (29.746, 3.15, (1.67776, 57.9)),
        (87.21, d7, None),
        (96.118, 0.45, (2.001, 29.1)),
        (6.362, 2.92, None),
        (-22.4, 1.2, (1.95906, 17.5)),  # 10
        (-11.647, 0.4, (2.001, 29.1)),
        (29.403, 0.1, None),
        (15.877, 2.3, (1.95906, 17.5)),
        (-21.598, 0.4, (2.001, 29.1)),
        (-11361.397, d15, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (17.56, 2.22, (1.76802, 49.2)),
        (324.482, 0.1, None),
        (27.159, 1.92, (1.43875, 94.9)),
        (-190.306, 0.1, None),  # 20
        (72.053, 0.6, (1.94436, 23.6)),
        (31.893, d22, None),
        (30.396, 1.71, (1.55332, 71.7)),
        (-36.711, 0.1, None),
        (19.678, 0.5, (1.95906, 17.5)),  # 25
        (13.484, 2.92, (1.43875, 94.9)),
        (-21.276, d27, None),
        (-21.221, 0.5, (1.9996, 29.3)),
        (9.841, 1.37, None),
        (45.847, 1.33, (1.80816, 22.8)),  # 30
        (-12.172, 0.5, None),
        (0.0, 2.2, (1.516, 64.2)),
        (0.0, 3.89, None),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
