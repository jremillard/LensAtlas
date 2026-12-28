"""US11372219B2/example-5: zoom lens, 17 elements, 9.01 to 24 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d12, d13, d19, d25, d28
    1: (9.01, 4.12, 67.4, 31.1, 0.94, 2.75, 2.22, 7.33),
    2: (18.07, 4.12, 50.13, 6.48, 1.07, 2.62, 3.31, 23.06),
    3: (24.0, 4.12, 42.04, 0.73, 0.93, 2.75, 3.67, 33.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.737337, -2.31563e-06, -5.2613e-09, 1.69229e-11, -4.97111e-14, 4.36407e-17, -1.23662e-20),
    3: (0.0, -1.18734e-06, 1.78311e-08, -4.10347e-11, 5.59043e-14, -4.2972e-17, 1.38568e-20),
    5: (0.0, -9.31815e-06, -1.4459e-09, -7.95301e-11, 2.2829e-13, -2.26814e-16, 5.83121e-20),
    28: (0.0, 5.12114e-05, 2.76391e-08, 2.27567e-09, -5.39353e-11, 4.1542e-13, -1.25628e-15),
}  # fmt: skip


def rows(d12, d13, d19, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.321, 2.9, (1.61544, 44.6)),  # 1
        (20.976, 12.69, None),
        (82.349, 2.3, (1.53775, 74.7)),
        (29.492, 6.15, None),
        (31.456, 2.1, (2.00069, 25.5)),  # 5
        (22.861, 5.2, None),
        (44.414, 1.3, (2.0509, 26.9)),
        (21.405, 9.21, None),
        (-45.664, 1.15, (1.59522, 67.7)),
        (56.056, 0.15, None),  # 10
        (39.931, 6.34, (1.85478, 24.8)),
        (-77.347, d12, None),
        (0.0, d13, None),  # 13: stop
        (31.834, 0.65, (1.95906, 17.5)),
        (14.0, 6.09, (1.85025, 30.1)),  # 15
        (-240.881, 0.87, None),
        (-41.593, 0.65, (1.883, 40.8)),
        (20.971, 4.77, (1.92286, 20.9)),
        (-109.959, d19, None),
        (16.014, 0.95, (2.0509, 26.9)),  # 20
        (12.492, 7.56, (1.497, 81.5)),
        (-77.792, 0.15, None),
        (19.037, 0.95, (2.0509, 26.9)),
        (10.689, 6.81, (1.497, 81.5)),
        (210.395, d25, None),  # 25
        (-67.49, 1.18, (1.90043, 37.4)),
        (23.987, 4.37, (1.497, 81.5)),
        (-72.489, d28, None),
        (-96.572, 5.85, (1.804, 46.6)),
        (-37.459, 11.45, None),  # 30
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
