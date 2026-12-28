"""US7974012B2/example-2: zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d26, d31
    1: (18.4, 3.6, 38.7, 1.805, 17.359, 2.4, 3.9, 39.590247),
    2: (55.0, 5.1, None, 23.781, 4.967, 4.774, 1.526, 61.926028),
    3: (102.5, 5.8, None, 35.292, 0.2, 5.3, 1.0, 74.547639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (13.0947, 1.4696e-05, -6.4804e-08, 1.0171e-10, -3.1116e-14),
    21: (-0.0124, 1.3777e-05, -2.4322e-08, 0.0, 0.0),
    31: (673.6493, 1.0175e-05, -3.1794e-08, 4.9092e-11, -9.156e-13),
}  # fmt: skip


def rows(d5, d14, d20, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.9672, 1.8, (1.84666, 23.78)),  # 1
        (59.7282, 7.1441, (1.612832, 63.88)),
        (-804.2555, 0.1, None),
        (48.3636, 4.415, (1.753624, 49.99)),
        (134.2879, d5, None),  # 5
        (82.4998, 0.2, (1.55389, 38.09)),
        (67.3309, 1.0, (1.765402, 50.68)),
        (12.0115, 6.3636, None),
        (-27.7455, 1.0, (1.832009, 37.22)),
        (30.1271, 0.7433, None),  # 10
        (27.3964, 5.4311, (1.848138, 23.01)),
        (-24.9508, 0.8224, None),
        (-20.1588, 1.0028, (1.831988, 37.28)),
        (-77.9331, d14, None),
        (0.0, 1.1, None),  # 15: stop
        (25.6704, 1.75, (1.84666, 23.78)),
        (14.9708, 4.0262, (1.519, 53.27)),
        (-77.373, 0.2, None),
        (26.5715, 2.6614, (1.507189, 80.31)),
        (-108.7086, d20, None),  # 20
        (-48.1707, 0.15, (1.55389, 38.09)),
        (-50.0223, 1.0, (1.834, 37.16)),
        (16.6138, 2.8272, (1.805181, 25.43)),
        (142.9395, 4.6, None),
        (-17.7429, 1.0, (1.729242, 54.65)),  # 25
        (-23.979, d26, None),
        (49.0756, 5.5104, (1.494951, 66.05)),
        (-20.6592, 0.2115, None),
        (32.8049, 7.1815, (1.48749, 70.41)),
        (-15.5785, 1.4, (1.8061, 40.78)),  # 30
        (-656.8808, d31, None),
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
