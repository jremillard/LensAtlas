"""US9146388B2/example-4: zoom lens, 13 elements, 4.51 to 135 mm, f/1.8 to 4.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.51, 1.8, 32.04, 0.6, 38.1, 0.98, 7.02),
    2: (49.24, 3.6, 3.49, 32.58, 7.54, 6.02, 1.98),
    3: (135.0, 4.9, 1.27, 39.1, 2.56, 0.99, 7.01),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.0840076, -1.18328e-05, 7.48392e-09, 2.64192e-09),
    14: (0.0, 1.75182e-04, -6.2647e-07, 0.0),
    18: (-13.0896, -1.22274e-04, 4.16829e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.511, 1.3, (2.00069, 25.5)),  # 1
        (33.865, 5.23, (1.497, 81.5)),
        (-252.957, 0.15, None),
        (33.735, 2.66, (1.59522, 67.7)),
        (85.661, d5, None),  # 5
        (55.88, 0.55, (1.883, 40.8)),
        (8.796, 3.69, None),
        (-15.933, 0.5, (1.83481, 42.7)),
        (12.697, 0.4, None),
        (14.128, 1.58, (1.95906, 17.5)),  # 10
        (0.0, d11, None),
        (0.0, 1.0, None),  # 12: stop
        (10.033, 3.89, (1.76802, 49.2)),
        (209.601, 0.15, None),
        (14.493, 0.6, (1.95906, 17.5)),  # 15
        (8.463, 1.28, None),
        (11.79, 3.15, (1.55332, 71.7)),
        (-20.121, d18, None),
        (70.404, 0.55, (1.883, 40.8)),
        (5.868, 1.07, (1.92286, 18.9)),  # 20
        (8.13, d21, None),
        (0.0, 9.0, (1.90366, 31.3)),
        (0.0, 1.49, None),
        (11.665, 0.5, (1.92286, 18.9)),
        (7.375, 2.74, (1.6968, 55.5)),  # 25
        (-26.741, 3.07, None),
        (0.0, 1.44, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
