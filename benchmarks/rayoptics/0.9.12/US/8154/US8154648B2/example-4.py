"""US8154648B2/example-4: zoom lens, 8 elements, 4.97 to 23.29 mm, f/2.86 to 6.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.97, 2.86, 41.895, 15.64, 2.87, 2.84),
    2: (11.14, 4.66, None, 5.2, 9.7, 1.97),
    3: (23.29, 6.02, None, 0.2, 21.04, 2.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.79963e-04, -1.48583e-05, 2.04528e-07, -1.26564e-09),
    2: (0.0, 3.39406e-04, -1.07046e-05, -1.11476e-07, 1.68906e-10),
    5: (0.0, -1.26615e-04, -1.07869e-05, 6.1318e-06, 0.0),
    6: (0.0, 8.19692e-04, 4.53322e-06, 1.0533e-05, 3.1952e-08),
    13: (0.0, -2.57078e-04, -1.48954e-04, 1.07509e-05, -8.21444e-08),
    14: (0.0, 9.62948e-04, -1.55832e-04, 6.49494e-06, 8.75571e-08),
    15: (0.0, 2.48017e-03, -3.09823e-04, 1.14834e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-29.77, 0.85, (1.85135, 40.1)),  # 1
        (7.223, 1.69, None),
        (11.193, 1.67, (2.00178, 19.3)),
        (25.783, d4, None),
        (5.028, 1.88, (1.58313, 59.38)),  # 5
        (26.919, 0.1, None),
        (8.396, 1.48, (1.883, 40.76)),
        (32.017, 0.6, (1.84666, 23.78)),
        (4.168, 0.6, None),
        (9.935, 1.09, (1.65412, 39.68)),  # 10
        (-61.878, 0.3, None),
        (0.0, d12, None),  # 12: stop
        (-15.998, 1.9, (1.55332, 71.68)),
        (-6.455, d14, None),
        (-7.654, 0.85, (1.5254, 56.25)),  # 15
        (-15.418, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
