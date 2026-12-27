"""US8526116B2/example-15: zoom lens, 13 elements, 5.05 to 48.54 mm, f/3.95 to 7.04. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.05, 3.95, 38.915, 0.37, 13.46, 11.02, 3.64, 1.56),
    2: (14.0, 4.29, None, 6.66, 7.17, 5.82, 5.58, 4.82),
    3: (48.54, 7.04, None, 13.3, 0.51, 0.48, 9.69, 6.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.24832e-05, 6.31971e-08, -8.27908e-09),
    6: (0.0, -1.09287e-04, -2.35334e-08, -4.30611e-09),
    7: (0.0, 3.4623e-05, 4.65553e-07, -1.01576e-10),
    8: (0.0, 1.58583e-04, 1.64633e-08, -5.91667e-09),
    9: (0.0, -3.66388e-05, -5.04628e-07, -1.15637e-07),
    10: (0.0, 2.95952e-05, 2.25204e-07, -7.86366e-09),
    16: (0.0, -1.64568e-04, -1.05784e-06, -2.51354e-08),
    17: (0.0, 1.36188e-04, -5.89279e-07, 2.03536e-08),
    25: (0.0, 3.05336e-04, -1.69536e-06, 1.36858e-07),
    26: (0.0, 4.24812e-04, -3.79914e-06, 2.10868e-07),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-129.166, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (0.0, 13.0, (2.001, 29.14)),
        (0.0, 0.2, None),
        (65.65, 2.11, (1.4971, 81.56)),  # 5
        (-21.117, 0.2, None),
        (13.823, 1.85, (1.55332, 71.68)),
        (5692.2, d8, None),
        (-907.669, 0.4, (1.85135, 40.1)),
        (8.467, 1.62, None),  # 10
        (-9.091, 0.39, (1.59282, 68.63)),
        (30.439, 0.2, None),
        (20.306, 1.56, (1.92286, 20.88)),
        (-48.932, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.534, 2.69, (1.58313, 59.38)),
        (-25.694, 0.2, None),
        (9.329, 2.44, (1.59551, 39.24)),
        (-8.081, 0.4, (1.91082, 35.25)),
        (4.135, 2.13, (1.497, 81.54)),  # 20
        (-21.153, d21, None),
        (23.639, 1.4, (1.64769, 33.79)),
        (-7.477, 0.43, (1.883, 40.76)),
        (5.877, d24, None),
        (18.883, 2.43, (1.53172, 48.84)),  # 25
        (-9.202, 2.37, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 30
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
