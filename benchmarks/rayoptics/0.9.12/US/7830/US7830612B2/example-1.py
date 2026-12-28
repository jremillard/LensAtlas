"""US7830612B2/example-1: zoom lens, 11 elements, 4.34 to 42.42 mm, f/3.1 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d22
    1: (4.34, 3.1, 41.6, 0.46, 13.63, 1.53, 2.29, 4.08),
    2: (13.47, 4.38, 15.95, 12.62, 5.23, 2.77, 7.64, 2.82),
    3: (42.42, 5.77, 5.19, 24.1, 0.85, 3.01, 12.97, 2.03),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-1.53973, -1.70567e-04, 2.06757e-05, -1.75786e-06, 8.45932e-09),
    13: (-3.81666, 1.77528e-04, 2.11832e-05, -1.19231e-06, 1.78553e-08),
    19: (0.895045, -7.28776e-05, 8.74312e-06, -2.04432e-07, 3.51374e-09),
    20: (0.370279, 2.87976e-04, -2.79339e-05, 5.99582e-06, -3.97598e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.387, 0.91, (1.84666, 23.9)),  # 1
        (29.238, 3.92, (1.48749, 70.2)),
        (-274.226, 0.63, None),
        (33.397, 2.47, (1.713, 53.9)),
        (107.612, d5, None),  # 5
        (102.207, 1.07, (1.883, 40.8)),
        (5.722, 2.8, None),
        (-22.53, 0.89, (1.7725, 49.6)),
        (17.499, 0.08, None),
        (10.741, 2.69, (1.92286, 18.9)),  # 10
        (72.161, d11, None),
        (15.035, 0.99, (1.58313, 59.4)),
        (-13.224, 1.28, None),
        (0.0, 2.03, None),  # 14: stop
        (71.351, 1.49, (1.92286, 18.9)),  # 15
        (9.857, 0.17, None),
        (10.414, 1.63, (1.7725, 49.6)),
        (-9.896, d18, None),
        (32.734, 1.04, (1.6935, 53.2)),
        (5.68, d20, None),  # 20
        (-610.102, 1.6, (1.883, 40.8)),
        (-11.363, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.59, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
