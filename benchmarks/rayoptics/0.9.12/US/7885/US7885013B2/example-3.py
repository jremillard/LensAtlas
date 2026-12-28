"""US7885013B2/example-3: zoom lens, 9 elements, 5.09 to 49.16 mm, f/3.23 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (5.09, 3.23, 40.46, 0.18, 16.03, 2.8, 3.99),
    2: (8.83, 4.16, 23.585, 3.42, 12.14, 7.98, 3.36),
    3: (15.82, 4.93, 13.445, 8.36, 8.57, 11.59, 3.67),
    4: (28.27, 5.67, 7.715, 12.73, 5.7, 15.14, 3.36),
    5: (49.16, 6.0, 4.49, 16.17, 1.75, 16.56, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 7.3461e-06, 3.10401e-09, -2.13114e-10, 1.2124e-12),
    5: (9.661, 1.06284e-05, -1.57115e-06, 3.70202e-08, -2.77466e-10),
    6: (0.42, 2.60126e-05, 4.72986e-06, -4.04118e-07, 3.4161e-09),
    10: (-1.493, -3.503e-04, -1.64241e-06, 1.22037e-07, -6.35735e-09),
    12: (1.007, -1.10618e-03, -2.7754e-05, -2.42568e-06, 9.10635e-09),
    13: (-5.208, 3.37105e-04, 9.77823e-06, -2.56919e-06, 2.7429e-07),
    17: (0.0, 6.21981e-05, -2.54082e-06, 0.0, 0.0),
    18: (0.0, 1.38383e-04, -5.28746e-06, 5.23493e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.863, 0.8, (2.0017, 20.64)),  # 1
        (17.312, 0.1, None),
        (17.21, 3.62, (1.7725, 49.6)),
        (-191.434, d4, None),
        (-246.633, 0.8, (1.83481, 42.71)),  # 5
        (6.889, 2.58, None),
        (-335.277, 1.62, (2.10225, 16.79)),
        (-19.22, 0.1, None),
        (-17.266, 0.8, (1.83481, 42.71)),
        (57.203, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (5.805, 2.49, (1.6935, 53.21)),
        (-19.58, 0.12, None),
        (5.46, 1.46, (1.497, 81.54)),
        (36.68, 0.78, (2.0033, 28.27)),  # 15
        (3.621, d16, None),
        (30.856, 2.96, (1.7433, 49.33)),
        (-14.638, d18, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
