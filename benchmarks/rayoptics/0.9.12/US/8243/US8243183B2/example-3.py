"""US8243183B2/example-3: zoom lens, 11 elements, 5.07 to 29.22 mm, f/3.69 to 5.7. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d20, d22
    1: (5.07, 3.69, 40.065, 1.06, 9.51, 8.54, 2.79, 2.72),
    2: (15.3, 5.6, None, 7.65, 2.92, 4.67, 7.29, 2.1),
    3: (29.22, 5.7, None, 9.54, 1.03, 0.2, 11.66, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.463, -6.3725e-05, -1.25277e-06, 3.52325e-08, -7.78871e-10),
    6: (0.062, 1.2094e-04, -1.4655e-06, 5.86427e-08, -9.98852e-10),
    7: (1.583, -4.03934e-04, 2.4624e-05, -9.9129e-08, -3.24687e-08),
    8: (-58.0, -3.3573e-04, 1.53012e-05, 9.58581e-07, -9.01726e-08),
    13: (0.632, -7.21213e-04, -4.47065e-06, 5.58784e-07, -4.21653e-08),
    14: (-8.781, 2.6118e-04, 1.07343e-05, 7.54335e-07, 9e-09),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.48, 0.6, (2.00069, 25.46)),  # 1
        (8.779, 2.48, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (17.953, 2.76, (1.6779, 55.34)),  # 5
        (-11.73, d6, None),
        (-14.13, 0.48, (1.83481, 42.71)),
        (26.644, 0.24, None),
        (178.449, 1.48, (1.92286, 20.88)),
        (-10.556, 0.49, (1.883, 40.76)),  # 10
        (34.173, d11, None),
        (0.0, d12, None),  # 12: stop
        (6.305, 3.1, (1.51633, 64.14)),
        (-16.369, 0.1, None),
        (14.446, 2.9, (1.497, 81.54)),  # 15
        (-6.961, 0.5, (1.7859, 44.2)),
        (-12.019, 0.17, None),
        (15.752, 2.2, (1.76182, 26.52)),
        (-5.348, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-23.42, 1.58, (1.51633, 64.14)),
        (-8.71, d22, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 25
        (0.0, 0.37, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
