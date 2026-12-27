"""US7859765B2/example-3: zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.18 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d7, d12, d16
    1: (6.46, 3.18, 33.37, 0.6, 11.82, 8.02, 1.03),
    2: (10.9, 4.24, None, 3.23, 5.51, 6.42, 6.31),
    3: (18.61, 6.0, None, 0.6, 1.5, 5.44, 13.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.642, 1.74468e-04, -9.25278e-07, 3.88088e-08, -7.40724e-10),
    3: (0.0, -1.27036e-03, -3.1126e-05, -8.83439e-07, 0.0),
    4: (0.0, -8.02474e-04, -3.1697e-05, -9.15728e-08, 1.44356e-09),
    7: (0.0, -8.79701e-05, 1.93385e-06, -2.39948e-07, 1.33126e-08),
    9: (0.0, -1.80618e-04, 4.46534e-07, 3.40266e-07, 0.0),
    12: (0.0, 1.77865e-03, 3.53295e-05, 8.80257e-06, 0.0),
    15: (-11.971, -1.7741e-03, 9.02388e-05, -4.31984e-06, 9.59109e-08),
}  # fmt: skip


def rows(d4, d7, d12, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-10.666, 7.2, (1.883, 40.76)),  # 1
        (0.0, 0.2, None),
        (42.875, 1.5, (1.8061, 40.92)),
        (-19.626, d4, None),
        (-10.516, 0.8, (1.883, 40.76)),  # 5
        (13.808, 1.54, (1.82114, 24.06)),
        (-33.671, d7, None),
        (0.0, -0.5, None),  # 8: stop
        (5.114, 2.3, (1.58313, 59.38)),
        (23.448, 0.58, (1.84666, 23.78)),  # 10
        (7.427, 2.5, (1.59201, 67.02)),
        (-100.639, d12, None),
        (59.53, 1.0, (1.497, 81.54)),
        (-56.357, 0.7, None),
        (-9.457, 1.2, (1.497, 81.54)),  # 15
        (-54.366, d16, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.32, None),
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
