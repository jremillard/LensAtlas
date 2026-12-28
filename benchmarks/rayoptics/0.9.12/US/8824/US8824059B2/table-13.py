"""US8824059B2/table-13: zoom lens, 9 elements, 5.14 to 14.81 mm, f/2.8 to 4.6. RayOptics 0.9.12.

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
    1: (5.14, 2.8, 46.1, 4.721, 20.111, 9.314, 0.53014),
    2: (10.0, 3.7, 25.6, 3.491, 6.094, 15.153, 0.530981),
    3: (14.81, 4.6, 17.6, 3.274, 1.31, 20.72, 0.531011),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.497e-05, -2.593e-07, 8.86e-10),
    11: (0.0, -7.322e-05, -3.192e-06, 0.0),
    12: (0.0, 4.259e-04, -1.23e-05, 2.503e-07),
    16: (0.0, 6.298e-04, -1.952e-05, 0.0),
    17: (0.0, 7.105e-04, 4.132e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.098, 1.637, (1.83481, 37.1)),  # 1
        (23.574, 0.2, (1.52972, 42.7)),
        (16.883, 1.2, None),
        (31.286, 1.335, (1.804, 45.8)),
        (8.865, 3.198, None),  # 5
        (96.932, 1.1, (1.6968, 55.5)),
        (11.568, d7, None),
        (16.474, 2.484, (1.84666, 23.8)),
        (48.064, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (7.364, 4.726, (1.49856, 81.3)),
        (-37.019, 0.199, None),
        (16.966, 1.997, (1.497, 81.6)),
        (-18.087, 2.02, (1.834, 37.3)),
        (9.341, 0.614, None),  # 15
        (13.652, 2.035, (1.552, 68.9)),
        (-18.848, d17, None),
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
