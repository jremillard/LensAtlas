"""US9274325B2/example-10: zoom lens, 17 elements, 55.47 to 195 mm, f/4.5 to 6.45. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d10, d23, d26, d29
    1: (55.47, 4.5, 13.83, 1.35, 15.58, 2.0, 11.75, 15.62),
    2: (136.0, 5.66, 5.74, 26.59, 3.94, 4.59, 12.46, 26.04),
    3: (195.0, 6.45, 4.01, 33.72, 0.8, 2.1, 14.84, 36.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, -8.9553e-05, 6.14264e-07, 8.75879e-09, -3.0765e-11, -3.61424e-13),
    18: (0.0, 2.59433e-05, 1.07052e-06, 9.3127e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d23, d26, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.449, 3.0, (1.48749, 70.2)),  # 1
        (194.057, 0.2, None),
        (71.209, 1.5, (1.8061, 40.9)),
        (32.196, 5.2, (1.48749, 70.2)),
        (-273.014, d5, None),  # 5
        (-118.507, 0.9, (1.72, 50.2)),
        (16.603, 2.7, (1.84666, 23.9)),
        (39.801, 2.1, None),
        (-32.865, 0.9, (1.7725, 49.6)),
        (429.045, d10, None),  # 10
        (22.043, 3.6, (1.66672, 48.3)),
        (-137.318, 1.9, None),
        (15.514, 5.0, (1.497, 81.5)),
        (-80.473, 0.9, (1.84666, 23.9)),
        (29.212, 2.9, None),  # 15
        (0.0, 3.1, None),  # 16: stop
        (84.225, 2.2, (1.58313, 59.4)),
        (5000.0, 3.5, None),
        (-78.604, 1.5, (1.8061, 33.3)),
        (-19.127, 0.6, (1.6935, 53.2)),  # 20
        (24.562, 3.0, None),
        (17.392, 2.8, (1.48749, 70.2)),
        (-36.787, d23, None),
        (184.362, 0.6, (1.6968, 55.5)),
        (10.993, 2.0, (1.54072, 47.2)),  # 25
        (26.744, d26, None),
        (-33.231, 3.3, (1.762, 40.1)),
        (-14.064, 1.0, (1.51633, 64.1)),
        (-81.157, d29, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, 2.38, None),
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
