"""US7885013B2/example-1: zoom lens, 9 elements, 5.09 to 49.2 mm, f/3.22 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.09, 3.22, 40.61, 0.18, 16.03, 2.81, 3.98),
    2: (8.84, 4.16, 23.615, 3.42, 12.14, 8.01, 3.33),
    3: (15.85, 4.92, 13.43, 8.37, 8.57, 11.62, 3.64),
    4: (28.34, 5.67, 7.695, 12.73, 5.7, 15.18, 3.32),
    5: (49.2, 6.0, 4.48, 16.17, 1.75, 16.59, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.81891e-06, 2.74618e-09, -2.00369e-10, 1.08689e-12),
    4: (9.661, -1.41838e-05, -5.59393e-07, 1.82188e-08, -1.50719e-10),
    5: (0.42, 3.41139e-05, 5.5248e-06, -3.10379e-07, 2.5304e-09),
    8: (-1.493, -3.62339e-04, -2.3427e-06, 1.00616e-07, -6.28966e-09),
    10: (1.006, -1.09878e-03, -2.81148e-05, -2.28722e-06, 5.34921e-10),
    11: (-5.208, 3.43986e-04, 9.45047e-06, -2.32836e-06, 2.56249e-07),
    15: (0.0, 5.71049e-05, -2.81592e-06, 0.0, 0.0),
    16: (0.0, 1.3103e-04, -5.22363e-06, 4.69431e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.448, 0.8, (2.0017, 20.64)),  # 1
        (17.142, 3.62, (1.7725, 49.6)),
        (-205.108, d3, None),
        (-255.591, 0.8, (1.83481, 42.71)),
        (6.84, 2.6, None),  # 5
        (-173.737, 1.63, (2.10225, 16.79)),
        (-18.519, 0.8, (1.83481, 42.71)),
        (49.763, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.805, 2.49, (1.6935, 53.21)),  # 10
        (-19.622, 0.13, None),
        (5.459, 1.46, (1.497, 81.54)),
        (37.187, 0.78, (2.0033, 28.27)),
        (3.624, d14, None),
        (31.175, 2.98, (1.7433, 49.33)),  # 15
        (-14.538, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
