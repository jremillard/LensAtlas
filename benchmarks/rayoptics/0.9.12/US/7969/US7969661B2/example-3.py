"""US7969661B2/example-3: zoom lens, 8 elements, 14.28 to 41.22 mm, f/3.64 to 5.77. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d14
    1: (14.28, 3.64, 41.6, 29.769, 9.781),
    2: (24.25, 4.49, None, 12.196, 20.766),
    3: (41.22, 5.77, None, 1.834, 39.603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4735, -8.1098e-06, -7.8008e-08, 3.0281e-10, -3.2616e-12),
    15: (-0.5651, 3.9089e-05, 6.4383e-07, -1.9877e-09, 0.0),
    16: (0.0398, 6.9134e-05, 5.3315e-07, -6.7037e-10, -1.1823e-12),
}  # fmt: skip


def rows(d4, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (270.688, 1.951, (1.7725, 49.6)),  # 1
        (11.214, 4.795, None),
        (18.737, 3.672, (1.84666, 23.78)),
        (31.007, d4, None),
        (21.11, 2.618, (1.83481, 42.71)),  # 5
        (0.0, 3.246, None),
        (0.0, 0.9, None),  # 7: stop
        (17.073, 3.84, (1.497, 81.54)),
        (-19.664, 0.907, (1.90366, 31.32)),
        (17.527, 4.416, None),  # 10
        (120.767, 2.1, (1.6968, 55.53)),
        (-29.574, 2.145, None),
        (101.163, 2.059, (1.62004, 36.26)),
        (-79.934, d14, None),
        (-23.233, 2.2, (1.58313, 59.38)),  # 15
        (-22.235, 11.3, None),
        (0.0, 4.082, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
    # From surface 16, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
