"""US8243183B2/example-4: zoom lens, 11 elements, 4.35 to 20.46 mm, f/3.66 to 5.36. RayOptics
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
    1: (4.35, 3.66, 44.0, 1.24, 8.27, 8.95, 2.7, 3.17),
    2: (9.96, 5.13, None, 6.45, 3.06, 5.77, 6.96, 2.1),
    3: (20.46, 5.36, None, 8.51, 1.0, 0.2, 12.53, 2.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -5.88336e-05, 1.52215e-06, -1.2035e-08, 0.0),
    6: (0.204, 9.91349e-05, 1.39733e-06, 4.39213e-09, -4.01287e-11),
    7: (0.0, 3.13817e-05, 2.04146e-08, 0.0, 0.0),
    8: (0.0, -1.85162e-04, 1.00049e-06, 0.0, 0.0),
    13: (0.0, -4.31729e-04, -3.90485e-06, 0.0, 0.0),
    14: (0.0, 3.91453e-04, -3.66052e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d12, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.265, 0.6, (2.00069, 25.46)),  # 1
        (7.334, 3.85, None),
        (0.0, 8.65, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (29.359, 3.3, (1.6779, 55.34)),  # 5
        (-10.534, d6, None),
        (-12.163, 0.48, (1.83481, 42.71)),
        (38.152, 0.16, None),
        (71.455, 1.45, (1.92286, 20.88)),
        (-12.037, 0.49, (1.883, 40.76)),  # 10
        (39.225, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.818, 3.04, (1.52542, 55.78)),
        (-14.294, 0.1, None),
        (26.683, 2.9, (1.497, 81.54)),  # 15
        (-6.359, 0.5, (1.65844, 50.88)),
        (-9.946, 0.1, None),
        (8.346, 2.0, (1.497, 81.54)),
        (-22.947, 0.48, (2.00069, 25.46)),
        (4.4, d20, None),  # 20
        (-57.291, 1.8, (1.84666, 23.78)),
        (-11.803, d22, None),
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
