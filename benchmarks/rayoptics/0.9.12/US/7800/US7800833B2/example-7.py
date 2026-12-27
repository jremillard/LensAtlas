"""US7800833B2/example-7: zoom lens, 9 elements, 5.12 to 49.08 mm, f/3.26 to 6. RayOptics 0.9.12.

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
    1: (5.12, 3.26, 40.23, 0.18, 16.03, 2.98, 4.0),
    2: (15.83, 4.97, None, 8.28, 8.34, 11.72, 3.73),
    3: (49.08, 6.0, None, 16.32, 1.61, 16.76, 3.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.23054e-05, 2.60212e-09, -3.07823e-10, 1.71458e-12),
    4: (7.869, 3.85724e-05, -1.69314e-06, 4.09224e-08, -3.42105e-10),
    5: (0.227, 4.89518e-05, 5.35203e-06, -5.51299e-07, 1.60553e-08),
    9: (-1.493, -3.26017e-04, 9.90185e-07, -1.35284e-07, -1.79042e-09),
    11: (0.781, -1.18366e-03, -2.67284e-05, -2.83249e-06, 2.20918e-08),
    12: (-2.672, 4.44282e-04, 1.65015e-05, -3.53535e-06, 3.82848e-07),
    16: (0.0, 5.39933e-05, -2.94851e-06, 0.0, 0.0),
    17: (0.0, 1.52333e-04, -7.37192e-06, 8.02981e-08, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.302, 0.8, (2.0017, 20.64)),  # 1
        (15.365, 3.62, (1.58913, 61.14)),
        (-104.689, d3, None),
        (-93.884, 0.8, (1.83481, 42.71)),
        (6.716, 2.58, None),  # 5
        (-700.605, 1.68, (2.10225, 16.79)),
        (-19.733, 0.1, None),
        (-17.664, 0.8, (1.83481, 42.71)),
        (95.016, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (5.42, 2.49, (1.6935, 53.21)),
        (-19.583, 0.08, None),
        (5.498, 1.46, (1.497, 81.54)),
        (34.975, 0.54, (2.0033, 28.27)),
        (3.525, d15, None),  # 15
        (39.743, 3.0, (1.7433, 49.33)),
        (-13.961, d17, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 20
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
