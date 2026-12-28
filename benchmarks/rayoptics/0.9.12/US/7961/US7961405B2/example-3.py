"""US7961405B2/example-3: zoom lens, 7 elements, 3.71 to 23.15 mm, f/2.78 to 7.06. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (3.71, 2.78, 38.97, 16.23, 3.28, 3.22),
    2: (10.66, 4.56, 19.98, 3.9, 11.29, 3.13),
    3: (23.15, 7.06, 9.5, 0.35, 25.53, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (34.1214, 3.60248e-05, 2.28003e-06, -2.851e-08, 8.30706e-11),
    2: (-2.20877, 1.19532e-03, -1.2175e-05, 4.66646e-07, -9.65086e-09),
    5: (-0.223151, -2.8175e-04, -6.44104e-06, 3.80085e-07, -2.73024e-08),
    14: (-45.4734, -2.90735e-04, -1.54413e-05, 1.3878e-06, -3.65759e-08),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-51.261, 1.05, (1.84954, 40.1)),  # 1
        (5.402, 1.69, None),
        (9.249, 1.7, (2.14352, 17.8)),
        (15.787, d4, None),
        (5.835, 1.56, (1.84954, 40.1)),  # 5
        (44.039, 0.2, None),
        (7.665, 1.1, (1.804, 46.6)),
        (-29.253, 0.4, (2.00069, 25.5)),
        (4.515, 0.82, None),
        (39.55, 0.9, (1.7725, 49.6)),  # 10
        (-12.53, 0.5, None),
        (0.0, 0.0, None),  # 12: stop
        (0.0, d13, None),
        (-38.095, 1.7, (1.7433, 49.3)),
        (-12.928, d15, None),  # 15
        (0.0, 0.8, (1.51633, 64.1)),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
