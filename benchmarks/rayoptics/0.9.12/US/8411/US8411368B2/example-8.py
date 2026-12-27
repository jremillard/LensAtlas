"""US8411368B2/example-8: zoom lens, 14 elements, 7.503 to 14.588 mm, f/4.05. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d12, d18, d25
    1: (7.503, 4.05212, 58.175, 22.7797, 4.0409, 2.4721, 19.659123),
    2: (10.448, 4.05214, None, 10.9625, 4.2922, 5.2084, 20.443936),
    3: (14.588, 4.05235, None, 2.4, 4.2922, 9.0924, 21.392756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.56544e-05, 1.56679e-08, 1.10484e-10, -6.49881e-13, 1.43574e-15),
    10: (0.0, -1.0396e-06, -1.13322e-07, 4.24478e-08, 0.0, 0.0),
    19: (0.0, -6.89822e-05, -4.22724e-07, 6.04668e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d12, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (35.5912, 2.0, (1.8042, 46.5)),  # 1
        (19.6, 6.2093, None),
        (46.5259, 2.0, (1.8047, 41)),
        (18.7138, 3.3754, None),
        (25.1217, 1.0, (1.8042, 46.5)),  # 5
        (18.0235, 7.2114, None),
        (-34.3639, 1.0, (1.497, 81.6)),
        (76.376, 2.0584, (1.84666, 23.8)),
        (551.5013, d9, None),
        (157.1576, 2.5599, (1.62628, 46.4)),  # 10
        (-6.9504, 0.7, (1.71758, 55.1)),
        (-24.7906, d12, None),
        (0.0, 6.0, None),  # 13: stop
        (99.2001, 0.7, (1.84505, 24.2)),
        (20.8254, 6.7028, (1.55487, 64.3)),  # 15
        (-20.278, 0.2, None),
        (21.9882, 1.8134, (1.72799, 28.1)),
        (89.5592, d18, None),
        (-49.6105, 1.8835, (1.497, 81.6)),
        (-16.0908, 0.2, None),  # 20
        (-36.2552, 0.7, (1.497, 81.6)),
        (-50.0865, 1.0, (1.82611, 25.3)),
        (16.1832, 1.1523, None),
        (41.3055, 3.1368, (1.4889, 70.3)),
        (-21.0864, d25, None),  # 25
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
