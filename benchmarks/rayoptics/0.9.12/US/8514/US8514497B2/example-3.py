"""US8514497B2/example-3: zoom lens, 7 elements, 4.43 to 21.4 mm, f/2.88 to 6.18. RayOptics 0.9.12.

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
    1: (4.43, 2.88, 41.18, 12.89, 2.75, 3.05, 1.009085),
    2: (12.99, 4.33, 16.61, 2.33, 11.89, 3.26, 1.036211),
    3: (21.4, 6.18, 10.26, 0.18, 21.03, 3.47, 1.089987),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.65184e-05, -1.21487e-06, -3.18748e-09, 0.0),
    2: (-0.700756, 2.62039e-05, 3.49027e-06, -2.61856e-07, 1.51007e-09),
    5: (-0.284282, -2.69892e-04, 1.85259e-06, -8.89015e-07, 6.29859e-08),
    13: (-15878.1, -1.79084e-04, 1.75362e-05, -1.11533e-06, 2.74547e-08),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-178.613, 1.05, (1.985, 29.1)),  # 1
        (5.772, 1.65, None),
        (10.309, 1.52, (2.194, 14.6)),
        (20.335, d4, None),
        (5.42, 1.47, (1.85135, 40.1)),  # 5
        (36.506, 0.2, None),
        (5.766, 1.05, (1.59201, 67)),
        (-116.735, 0.4, (1.80518, 25.4)),
        (3.635, 0.82, None),
        (54.983, 0.97, (1.72916, 54.7)),  # 10
        (-14.049, 0.5, None),
        (0.0, d12, None),  # 12: stop
        (-400.624, 1.41, (1.6968, 55.5)),
        (-18.47, d14, None),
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
