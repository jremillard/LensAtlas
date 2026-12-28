"""US9557544B2/example-4: zoom lens, 7 elements, 2.16 to 7.43 mm, f/1.45 to 2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14
    1: (2.16, 1.45, 48.3, 13.64, 3.0),
    2: (4.11, 1.92, 22.5, 5.83, 5.25),
    3: (7.43, 2.75, 12.2, 1.96, 9.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.00729555, -8.44011e-05, -2.69894e-05, 5.18401e-06, -1.56963e-07, 6.04399e-09),
    9: (0.0, 1.4707e-03, -4.22941e-05, 1.10377e-05, -2.49627e-07, 0.0),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1356.085, 0.4, (1.883, 40.8)),  # 1
        (11.444, 1.11, None),
        (-20.156, 0.4, (1.83481, 42.7)),
        (6.335, 1.29, None),
        (10.194, 0.95, (2.10205, 16.8)),  # 5
        (23.887, d6, None),
        (0.0, -0.7, None),  # 7: stop
        (5.282, 2.3, (1.6935, 53.2)),
        (503.803, 0.15, None),
        (4.971, 1.16, (1.48749, 70.2)),  # 10
        (9.228, 0.4, (1.92286, 18.9)),
        (3.792, 1.12, None),
        (9.038, 1.24, (1.6968, 55.5)),
        (-11.606, d14, None),
        (0.0, 0.8, (1.51, 60)),  # 15
        (0.0, 1.45, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    # From surface 14, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[13:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
