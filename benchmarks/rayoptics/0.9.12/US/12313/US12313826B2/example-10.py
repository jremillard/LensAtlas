"""US12313826B2/example-10: zoom lens, 13 elements, 4.432 to 145.611 mm, f/3.57 to 7.43. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d29
    1: (4.432, 3.567, 42.5005, 0.278, 26.913, 2.982, 9.275, 0.39986),
    2: (10.612, 4.361, None, 10.454, 13.53, 8.797, 7.435, 0.399575),
    3: (145.611, 7.435, None, 39.97, 1.598, 15.299, 14.504, 0.399878),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-2.173, 4.612e-04, -1.72721e-06, 0.0),
    16: (0.0, 1.73828e-04, 8.92317e-07, -5.35697e-08),
    24: (1.877, -1.20577e-04, 2.62458e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.43988, 0.95, (1.801, 34.92)),  # 1
        (36.00812, 3.75, (1.497, 81.73)),
        (-149.2042, 0.1, None),
        (34.83218, 2.65, (1.603, 65.44)),
        (280.45373, d5, None),  # 5
        (60.18046, 0.5, (1.62731, 59.3)),
        (6.3055, 3.715, None),
        (-12.51258, 0.55, (1.90366, 31.31)),
        (30.14088, 0.1, None),
        (15.65323, 2.4, (1.92286, 20.88)),  # 10
        (-15.92321, 0.4, None),
        (-10.4799, 0.55, (1.8061, 40.97)),
        (-89.27818, d13, None),
        (0.0, 0.7, None),  # 14: stop
        (7.22087, 2.2, (1.4971, 81.56)),  # 15
        (-25.69859, 0.1, None),
        (9.11323, 2.2, (1.53172, 48.78)),
        (75.26227, 0.4, (1.91082, 35.25)),
        (6.37325, 0.65, None),
        (14.90902, 1.7, (1.497, 81.73)),  # 20
        (-16.93987, d21, None),
        (18.44495, 0.6, (1.497, 81.73)),
        (6.77356, d23, None),
        (11.5, 2.2, (1.53113, 55.75)),
        (-35.52133, 0.6, None),  # 25
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.45, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, d29, None),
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
