"""US7974012B2/example-7: zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.7 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d27, d32
    1: (18.4, 3.7, 38.7, 1.805, 17.359, 2.4, 3.997, 38.850146),
    2: (55.0, 5.2, None, 23.781, 4.967, 4.774, 1.547, 61.185194),
    3: (102.5, 5.9, None, 35.291, 0.2, 5.3, 1.0, 73.84854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (9.4276, 1.4436e-05, -8.2156e-08, 1.8205e-10, -2.5845e-13),
    21: (-3.4536, 1.6708e-05, -8.0876e-09, 0.0, 0.0),
    32: (686.4144, 1.2806e-05, -2.808e-08, 2.4899e-11, -1.0361e-12),
}  # fmt: skip


def rows(d5, d14, d20, d27, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (124.9637, 1.8, (1.84666, 23.78)),  # 1
        (56.883, 7.1441, (1.612832, 63.88)),
        (-7734.1185, 0.1, None),
        (49.2404, 4.415, (1.753624, 49.99)),
        (144.3285, d5, None),  # 5
        (82.4998, 0.2, (1.55389, 38.09)),
        (67.3309, 1.0, (1.765402, 50.68)),
        (11.5199, 6.3636, None),
        (-27.5207, 1.0, (1.832009, 37.22)),
        (33.8876, 0.7433, None),  # 10
        (28.4691, 5.4311, (1.848138, 23.01)),
        (-26.0659, 0.8224, None),
        (-22.5881, 1.0028, (1.831988, 37.28)),
        (-100.4879, d14, None),
        (0.0, 1.1, None),  # 15: stop
        (23.7667, 1.75, (1.84666, 23.78)),
        (14.2775, 4.0262, (1.519, 53.27)),
        (-84.0994, 0.2, None),
        (25.296, 2.6614, (1.507189, 80.31)),
        (-199.9118, d20, None),  # 20
        (-48.1707, 0.15, (1.55389, 38.09)),
        (-50.0223, 1.0, (1.834, 37.16)),
        (19.0552, 0.72, None),
        (21.6558, 2.8272, (1.805181, 25.43)),
        (-1722.7441, 4.8673, None),  # 25
        (-20.2262, 1.0, (1.729242, 54.65)),
        (-31.0886, d27, None),
        (37.4227, 5.5104, (1.494951, 66.05)),
        (-21.3225, 0.2115, None),
        (32.6832, 7.1815, (1.48749, 70.41)),  # 30
        (-15.2216, 1.4, (1.8061, 40.78)),
        (429.234, d32, None),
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
