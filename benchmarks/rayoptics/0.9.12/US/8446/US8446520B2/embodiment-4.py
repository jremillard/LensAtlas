"""US8446520B2/embodiment-4: zoom lens, 8 elements, 5.271 to 12.369 mm, f/2.07 to 2.9. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.271, 2.07093, 41.6744, 20.6756, 4.5413, 4.3151, 3.9262, 0.885868),
    2: (8.0458, 2.41762, 30.6121, 9.1296, 4.0383, 5.9535, 5.2407, 0.882548),
    3: (12.3688, 2.90325, 21.1415, 1.5, 3.0, 7.9915, 7.8248, 0.870725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.81575, 4.07e-04, -1.69323e-06, 1.55354e-08, -6.73938e-11, 0.0),
    5: (2.34407, -2.77129e-04, -8.78661e-06, 1.99478e-07, -1.20026e-08, 0.0),
    9: (0.0552606, -2.18084e-04, 5.79842e-06, -5.60474e-07, 1.65403e-08, 0.0),
    15: (0.0, 5.1597e-05, 9.83168e-06, -1.34794e-06, 7.28423e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.0, 1.85, (1.68966, 53)),  # 1
        (7.084, 4.513, None),
        (13.824, 2.2, (1.92286, 20.9)),
        (19.672, d4, None),
        (10.578, 1.978, (1.8047, 41)),  # 5
        (100.0, 0.5, (1.7552, 27.5)),
        (12.659, d7, None),
        (0.0, 0.3, None),  # 8: stop
        (10.495, 2.484, (1.68863, 52.8)),
        (-61.255, 0.654, None),  # 10
        (11.539, 1.461, (1.835, 43)),
        (-24.348, 0.4, (1.72825, 28.3)),
        (6.093, d13, None),
        (13.018, 2.25, (1.60602, 57.4)),
        (120.996, d15, None),  # 15
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d17, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
