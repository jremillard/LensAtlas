"""US7692872B2/example-8: zoom lens, 10 elements, 5.14 to 48.77 mm, f/3.34 to 5.94. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d15, d17
    1: (5.14, 3.34, 39.7, 0.2, 16.01, 3.81, 3.65),
    2: (8.83, 4.22, 23.475, 3.68, 11.71, 8.26, 3.35),
    3: (15.86, 5.04, 13.43, 8.61, 8.09, 12.21, 3.62),
    4: (28.04, 5.74, 7.775, 13.19, 5.18, 15.58, 3.49),
    5: (48.77, 5.94, 4.52, 16.98, 1.13, 16.47, 3.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.40596e-06, 2.90241e-09, -1.31621e-10, 5.56532e-13),
    4: (9.661, 6.64183e-05, -1.72799e-07, -3.0765e-08, 2.41368e-10),
    6: (0.487, 1.64831e-04, 1.00413e-05, 2.05487e-07, -1.14355e-08),
    9: (-2.956, -3.23248e-04, -5.07611e-06, 2.2998e-07, -1.0995e-08),
    11: (0.983, -1.14283e-03, -3.98324e-05, -1.29308e-06, -7.14395e-08),
    12: (-9.537, 3.2731e-04, -5.55283e-06, 2.95069e-07, 1.14587e-07),
    16: (0.0, 6.07309e-05, -1.51566e-06, 0.0, 0.0),
    17: (0.0, 8.53815e-05, -4.11223e-06, 4.70838e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.439, 0.8, (2.0017, 20.64)),  # 1
        (17.417, 3.62, (1.7725, 49.6)),
        (-175.427, d3, None),
        (-298.762, 0.6, (1.83215, 52.64)),
        (5.81, 0.18, (1.63494, 23.22)),  # 5
        (6.908, 2.77, None),
        (-52.263, 1.36, (2.10225, 16.79)),
        (-20.087, 0.7, (1.83481, 42.71)),
        (-439.754, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.672, 2.38, (1.6935, 53.21)),
        (-19.883, 0.1, None),
        (5.524, 1.46, (1.497, 81.54)),
        (28.65, 0.7, (2.0033, 28.27)),
        (3.573, d15, None),  # 15
        (22.853, 2.63, (1.76802, 49.24)),
        (-19.395, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
