"""US8711489B2/example-1-1: zoom lens, 11 elements, 12.241 to 48.974 mm, f/3.57 to 6.43. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d15, d17
    1: (12.241, 3.57, 44.865, 7.9505, 28.0215, 2.0, 4.3941),
    2: (24.483, 4.79, None, 8.3129, 12.3494, 5.3427, 16.3611),
    3: (48.974, 6.43, None, 5.4557, 1.6162, 15.2915, 20.0028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.2653e-05, -1.6312e-07, 1.8274e-09, -9.6923e-12, 1.9376e-14),
    4: (0.0, -2.7562e-05, -2.9674e-07, 2.1253e-09, -1.3746e-11, 2.6063e-14),
    9: (0.0, -2.4478e-05, -7.4257e-07, 3.0322e-08, -5.5238e-10, 4.9598e-12),
    10: (0.0, 7.157e-05, -6.8993e-07, 2.9439e-08, -5.7702e-10, 5.689e-12),
    18: (0.0, 8.845e-05, -2.6679e-06, 4.235e-08, -3.7291e-10, 1.4152e-12),
    19: (0.0, 9.6408e-05, -2.3884e-06, 3.2859e-08, -2.5318e-10, 8.4509e-13),
}  # fmt: skip


def rows(d6, d8, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.39, 1.95, (1.788, 47.37)),  # 1
        (16.6323, 6.37, None),
        (60.0, 1.5, (1.58313, 59.38)),
        (16.6012, 2.63, None),
        (25.4912, 4.47, (1.84666, 23.78)),  # 5
        (944.5098, d6, None),
        (-23.3996, 1.2, (1.788, 47.37)),
        (-100.0, d8, None),
        (14.4588, 4.15, (1.58313, 59.38)),
        (-33.2321, 1.07, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (27.1904, 2.91, (1.56732, 42.82)),
        (-135.717, 0.94, (1.91082, 35.25)),
        (10.3769, 3.96, (1.497, 81.54)),
        (-19.5832, d15, None),  # 15
        (108.8658, 0.86, (1.7725, 49.6)),
        (14.0873, d17, None),
        (-80.0, 2.5, (1.5311, 55.91)),
        (-66.8694, 3.43, None),
        (-80.0, 3.4, (1.7847, 26.29)),  # 20
        (-26.1235, 12.47, None),
        (0.0, 4.08, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
