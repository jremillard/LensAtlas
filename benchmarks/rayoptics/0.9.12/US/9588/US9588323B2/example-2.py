"""US9588323B2/example-2: zoom lens, 30 elements, 25 to 125 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d19, d29, d32
    1: (25.0, 2.9, 29.42, 5.02, 63.88, 11.46),
    2: (125.0, 2.9, 6.44, 71.06, 4.28, 5.02),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.35934e-08, 8.99963e-14, 4.24102e-15, -1.29931e-18, -8.50884e-23, 5.43011e-26, 8.15368e-31),
    8: (0.0, 7.30477e-08, -1.22157e-11, 6.15167e-15, -3.91571e-18, 1.33529e-21, -1.55551e-25, -1.79104e-29),
}  # fmt: skip


def rows(d19, d29, d32):
    """Surfaces 1 to 55: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (2136.477, 4.5, (1.7725, 49.6)),  # 1
        (77.102, 23.58, None),
        (-262.316, 4.2, (1.6516, 58.5)),
        (438.504, 1.01, None),
        (151.432, 8.45, (1.80809, 22.8)),  # 5
        (337.008, 7.55, None),
        (583.754, 7.54, (1.48749, 70.2)),
        (-4431.103, 0.2, None),
        (283.511, 3.7, (1.801, 35)),
        (155.095, 2.76, None),  # 10
        (171.345, 16.14, (1.43875, 94.9)),
        (-324.922, 14.46, None),
        (210.803, 15.62, (1.497, 81.5)),
        (-214.608, 0.2, None),
        (142.109, 3.5, (1.801, 35)),  # 15
        (78.336, 26.7, (1.43875, 94.9)),
        (-246.585, 0.2, None),
        (179.468, 10.23, (1.618, 63.3)),
        (-2023.74, d19, None),
        (55.9, 2.0, (1.755, 52.3)),  # 20
        (35.913, 10.36, None),
        (-78.256, 2.0, (1.52249, 59.8)),
        (42.527, 8.31, None),
        (-61.363, 5.1, (1.72047, 34.7)),
        (-33.049, 0.31, None),  # 25
        (-32.374, 2.0, (1.618, 63.3)),
        (870.836, 0.2, None),
        (89.773, 5.1, (1.72047, 34.7)),
        (-344.862, d29, None),
        (-80.267, 1.7, (1.7725, 49.6)),  # 30
        (147.54, 4.34, (1.84666, 23.8)),
        (-696.469, d32, None),
        (0.0, 2.7, None),  # 33: stop
        (-253.572, 5.35, (1.79952, 42.2)),
        (-95.73, 0.2, None),  # 35
        (280.253, 5.24, (1.79952, 42.2)),
        (-345.579, 0.2, None),
        (77.65, 8.55, (1.79952, 42.2)),
        (-111.847, 1.94, (1.78472, 25.7)),
        (59.297, 0.2, None),  # 40
        (48.516, 5.89, (1.79952, 42.2)),
        (110.671, 16.33, None),
        (40.577, 7.64, (1.497, 81.5)),
        (-80.968, 1.7, (1.883, 40.8)),
        (78.43, 18.22, None),  # 45
        (-121.161, 5.01, (2.10205, 16.8)),
        (-55.369, 6.01, None),
        (-63.074, 1.7, (1.883, 40.8)),
        (35.155, 8.86, (1.497, 81.5)),
        (-69.12, 0.2, None),  # 50
        (55.866, 10.58, (1.497, 81.5)),
        (-38.265, 1.7, (1.883, 40.8)),
        (-200.646, 10.0, None),
        (65.714, 7.41, (1.497, 81.5)),
        (-191.292, 50.01, None),  # 55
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
