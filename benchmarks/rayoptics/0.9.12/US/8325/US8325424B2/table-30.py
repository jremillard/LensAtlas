"""US8325424B2/table-30: zoom lens, 8 elements, 5.168 to 24.323 mm, f/3.27 to 6.18. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1677, 3.26552, 38.2451, 0.6, 16.3737, 2.4277, 5.3218, 0.492451),
    2: (11.2241, 3.95949, None, 9.2713, 6.6282, 5.096, 6.0394, 0.491232),
    3: (24.3226, 6.17921, None, 11.8247, 1.3, 17.3459, 2.3979, 0.493598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.31031e-04, -1.09009e-06, 0.0, 0.0),
    5: (-3.29074, 2.12847e-03, -4.41308e-05, 1.38765e-06, -1.96733e-08),
    9: (-0.335821, -1.8798e-04, 2.72768e-05, -8.64444e-06, 9.435e-07),
    14: (0.0, 6.36985e-05, 2.61378e-06, -4.23871e-08, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.17398, 0.8, (1.84666, 23.8)),  # 1
        (23.2884, 3.2, (1.72916, 54.7)),
        (5217.683, d3, None),
        (-101.2928, 1.2, (1.85976, 40.6)),
        (5.588, 1.94, None),  # 5
        (8.3397, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.49421, 2.5, (1.77377, 47.2)),
        (49.59507, 0.4, (1.80518, 25.5)),  # 10
        (4.00635, 0.5, None),
        (15.55736, 1.8, (1.72916, 54.7)),
        (-14.61304, d13, None),
        (33.73569, 1.8, (1.58913, 61.3)),
        (-33.83382, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
