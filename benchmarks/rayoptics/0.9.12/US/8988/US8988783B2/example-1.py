"""US8988783B2/example-1: zoom lens, 16 elements, 12.27 to 39.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24
    1: (12.27, 2.88, 44.075, 0.7947, 21.1256, 1.35, 3.1082),
    2: (21.97, 2.88, None, 4.0667, 7.8959, 7.399, 9.9266),
    3: (39.2, 2.88, None, 22.3141, 1.5004, 13.2829, 10.5817),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 1.5542e-05, 0.0, 0.0),
    7: (0.3199, -1.3902e-05, -3.7218e-08, 0.0),
    15: (-0.356, -2.0358e-05, -8.8225e-09, -1.1013e-11),
    16: (0.0, -2.3426e-06, 0.0, 0.0),
    20: (-0.4174, -2.0888e-05, 2.0485e-08, -3.0249e-11),
    21: (3.345, 1.9632e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d24):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (182.0248, 2.4, (1.84666, 23.78)),  # 1
        (87.8417, 4.148, (1.60311, 60.64)),
        (0.0, 0.15, None),
        (62.0596, 3.883, (1.72916, 54.68)),
        (226.0435, d5, None),  # 5
        (298.9904, 1.5, (1.8061, 40.88)),
        (14.4879, 7.668, None),
        (-25.2722, 1.2, (1.7725, 49.6)),
        (83.5456, 0.15, None),
        (50.7017, 3.311, (1.92286, 20.88)),  # 10
        (-47.356, 3.294, None),
        (-18.1882, 1.1, (1.48749, 70.23)),
        (-43.8608, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (18.6553, 4.964, (1.497, 81.54)),  # 15
        (-63.1764, 5.244, None),
        (21.7188, 4.874, (1.497, 81.54)),
        (32.4127, 1.2, (1.92286, 20.88)),
        (14.7886, 1.632, None),
        (15.1321, 4.859, (1.58313, 59.38)),  # 20
        (-44.0345, d21, None),
        (-262.2626, 2.05, (1.84666, 23.78)),
        (-33.0062, 1.0, (1.72916, 54.68)),
        (17.1689, d24, None),
        (30.4652, 5.28, (1.497, 81.54)),  # 25
        (-36.5007, 0.363, None),
        (71.3147, 3.718, (1.48749, 70.23)),
        (-130.4071, 1.5, (1.902, 25.1)),
        (228.5548, 10.0027, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 30
        (0.0, 0.8, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
