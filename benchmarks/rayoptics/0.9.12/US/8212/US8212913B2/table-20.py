"""US8212913B2/table-20: zoom lens, 12 elements, 4.753 to 83.986 mm, f/2.92 to 5.04. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7529, 2.915, 38.5682, 0.6, 28.9912, 6.713, 5.378, 0.878778),
    2: (33.0026, 3.35985, None, 24.454, 3.3558, 4.7082, 11.7933, 0.870545),
    3: (83.9855, 5.03984, None, 29.7149, 2.1, 24.3615, 3.0057, 0.870892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.66508e-04, -1.15597e-05, 1.7962e-07, -1.39984e-09),
    9: (0.0, 2.47623e-04, -1.22743e-05, 2.02317e-07, -1.26666e-09),
    16: (0.0, -2.97915e-04, -1.99424e-06, -3.72882e-07, 8.76757e-09),
    19: (0.0, -2.54151e-05, 1.15768e-06, -1.5969e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.6246, 0.3, (1.84666, 23.8)),  # 1
        (31.2526, 4.3216, (1.497, 81.6)),
        (4446.75167, 0.15, None),
        (27.48777, 2.72, (1.73593, 51.6)),
        (60.21619, d5, None),  # 5
        (28.96503, 0.7, (2.0006, 25.5)),
        (7.24362, 4.317, None),
        (-19.98426, 0.3, (1.71386, 54.5)),
        (22.37765, 0.9366, None),
        (17.6008, 2.0576, (1.92286, 20.9)),  # 10
        (-28.82319, 0.3, (1.77494, 44.9)),
        (130.3043, d12, None),
        (0.0, 1.2, None),  # 13: stop
        (8.76142, 1.2628, (1.69188, 52.1)),
        (163.49317, 2.6496, None),  # 15
        (10.57314, 1.7636, (1.66903, 56.9)),
        (-8.70263, 0.4644, (1.72619, 32.7)),
        (6.8785, d18, None),
        (13.99649, 3.4247, (1.59108, 61.9)),
        (-14.99712, 0.3, (1.847, 23.8)),  # 20
        (-31.04929, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
