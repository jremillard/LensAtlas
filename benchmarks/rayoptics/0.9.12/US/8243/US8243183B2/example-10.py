"""US8243183B2/example-10: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.58 to 5.15. RayOptics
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
    1: (5.07, 3.58, 40.105, 0.55, 8.53, 8.16, 2.79, 3.1),
    2: (12.7, 5.16, None, 6.43, 2.65, 4.72, 7.23, 2.1),
    3: (23.87, 5.15, None, 8.46, 0.62, 0.2, 11.65, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.647, -8.16298e-05, -2.0404e-07, 2.26571e-08, -1.13361e-09),
    6: (-0.114, 4.85518e-05, -4.17413e-07, 4.52479e-08, -1.36138e-09),
    7: (0.38, -1.34104e-04, 1.44029e-05, -2.34216e-07, -6.62574e-09),
    8: (-7.713, -3.02131e-04, 1.62333e-05, -6.81665e-08, -2e-08),
    13: (-0.38, -2.34895e-04, 4.17991e-06, 2.92056e-07, -8.84243e-10),
    14: (2.063, 5.34754e-04, 1.22465e-06, 5.29461e-07, -1.09611e-09),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.535, 0.6, (2.00069, 25.46)),  # 1
        (7.949, 2.91, None),
        (0.0, 8.2, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (20.837, 2.66, (1.6779, 55.34)),  # 5
        (-11.817, d6, None),
        (-12.967, 0.48, (1.83481, 42.71)),
        (31.999, 0.28, None),
        (380.141, 1.45, (1.92286, 20.88)),
        (-10.697, 0.49, (1.883, 40.76)),  # 10
        (62.33, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.097, 3.1, (1.497, 81.54)),
        (-17.564, 0.1, None),
        (12.573, 0.5, (1.7859, 44.2)),  # 15
        (8.702, 2.8, (1.497, 81.54)),
        (-15.558, 0.28, None),
        (11.53, 2.0, (1.76182, 26.52)),
        (-9.107, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-53.517, 1.66, (1.51633, 64.14)),
        (-9.932, d22, None),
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
