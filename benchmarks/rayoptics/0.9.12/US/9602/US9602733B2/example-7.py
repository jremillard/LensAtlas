"""US9602733B2/example-7: zoom lens, 10 elements, 14.35 to 40.94 mm, f/3.64 to 5.83. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (14.35, 3.64, 41.69, 13.94, 2.92, 3.92),
    2: (24.24, 4.45, None, 5.23, 6.68, 5.51),
    3: (40.94, 5.83, None, 0.6, 11.24, 10.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 9.17035e-05, -7.69848e-07, 9.74662e-09),
    4: (0.0, 1.51523e-04, -2.62626e-07, 1.1823e-08),
    7: (0.0, -2.26957e-05, -1.45234e-06, 1.25258e-08),
    10: (0.0, 2.52188e-05, 1.51156e-06, 6.89294e-08),
    14: (0.0, 1.68569e-04, 6.35388e-07, 1.13058e-07),
    16: (0.0, 1.43321e-04, 7.31759e-07, -3.70416e-08),
    20: (0.0, -1.64132e-05, -1.80022e-07, 2.29197e-10),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.968, 0.8, (1.883, 40.76)),  # 1
        (11.379, 3.5, None),
        (-46.903, 0.5, (1.854, 40.39)),
        (26.303, 0.2, None),
        (13.197, 1.5, (1.94595, 17.98)),  # 5
        (23.113, d6, None),
        (13.67, 1.96, (1.497, 81.54)),
        (-861.231, 1.0, None),
        (0.0, 1.96, None),  # 9: stop
        (13.091, 3.46, (1.58313, 59.38)),  # 10
        (-11.195, 0.6, (1.80518, 25.42)),
        (-26.893, 0.56, None),
        (-29.575, 1.2, (1.7725, 49.6)),
        (-23.15, d14, None),
        (30.615, 0.4, (1.76802, 49.24)),  # 15
        (12.667, 1.2, None),
        (60.983, 0.4, (1.7725, 49.6)),
        (16.301, d18, None),
        (-46.698, 2.7, (1.76802, 49.24)),
        (-19.831, 12.0, None),  # 20
        (0.0, 3.0, (1.51633, 64.14)),
        (0.0, 0.65, None),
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
