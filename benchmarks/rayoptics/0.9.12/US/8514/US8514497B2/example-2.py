"""US8514497B2/example-2: zoom lens, 7 elements, 4.43 to 21.02 mm, f/2.88 to 6.18. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (4.43, 2.88, 41.15, 13.09, 3.15, 2.49, 1.003718),
    2: (9.1, 4.53, 23.07, 4.83, 8.53, 2.49, 1.017514),
    3: (21.02, 6.18, 10.44, 0.4, 22.27, 2.39, 1.093702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.64766, 1.12719e-03, -2.2316e-05, 5.79278e-07, -8.21851e-09),
    5: (0.209358, -3.46638e-04, -6.2685e-06, 2.56315e-07, -1.19124e-08),
    13: (-2050.86, 4.20507e-04, -3.30081e-05, 1.21213e-06, -1.79862e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-321.478, 1.05, (2.082, 30.4)),  # 1
        (5.979, 1.57, None),
        (10.908, 1.65, (2.18013, 15.5)),
        (28.499, d4, None),
        (7.38, 1.47, (1.84954, 40.1)),  # 5
        (-155.074, 0.2, None),
        (5.759, 1.58, (1.6968, 55.5)),
        (-18.858, 0.4, (1.80518, 25.4)),
        (3.81, 0.91, None),
        (-22.397, 0.87, (1.6968, 55.5)),  # 10
        (-9.861, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (57.572, 1.43, (1.6935, 53.2)),
        (-17.59, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, d16, None),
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
