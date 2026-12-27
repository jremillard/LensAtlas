"""US7974017B2/example-1: zoom lens, 7 elements, 5.07 to 24.35 mm, f/2.88 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (5.07, 2.88, 42.155, 17.41, 1.0, 2.1, 2.0),
    2: (11.51, 4.38, None, 6.09, 5.19, 4.03, 1.97),
    3: (24.35, 6.0, None, 1.5, 13.91, 5.89, 1.17),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.20847e-04, -5.71991e-06, 5.00877e-08, 0.0),
    2: (0.0, -4.56869e-05, -1.68478e-06, -3.14664e-07, 1.49291e-09),
    6: (0.0, -6.82322e-04, -1.81824e-05, -1.16955e-06, 0.0),
    7: (0.0, 3.1692e-04, -1.93076e-05, -4.66867e-07, 0.0),
    13: (0.0, 1.98305e-04, -1.3164e-05, 0.0, 0.0),
    14: (0.0, 5e-04, 0.0, 0.0, 0.0),
    15: (0.0, 9.87383e-04, -8.17534e-06, 1.62332e-07, -3.43516e-09),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-48.083, 0.7, (1.85135, 40.1)),  # 1
        (6.768, 1.4, None),
        (10.334, 1.9, (2.0017, 20.64)),
        (26.408, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.002, 2.15, (1.497, 81.54)),
        (-11.385, 0.05, None),
        (5.479, 1.7, (1.883, 40.76)),
        (68.227, 0.5, (2.0033, 28.27)),
        (3.568, 1.65, None),  # 10
        (0.0, d11, None),
        (-49.269, 0.7, (1.497, 81.54)),
        (25.077, d13, None),
        (19.132, 1.9, (1.85135, 40.1)),
        (-17.405, d15, None),  # 15
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
