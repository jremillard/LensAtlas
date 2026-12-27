"""US8325425B2/table-14: zoom lens, 8 elements, 6.134 to 40.121 mm, f/3.36 to 5.84. RayOptics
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
    1: (6.1338, 3.35969, 35.0631, 0.5, 17.0651, 3.8959, 5.6117, 0.494692),
    2: (15.6371, 3.84965, None, 11.4355, 5.3765, 4.3424, 7.8582, 0.537753),
    3: (40.1213, 5.84335, None, 18.9917, 1.45, 17.9582, 2.6709, 0.504292),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 8.0093e-05, -8.24171e-07, 7.0248e-09, 0.0),
    5: (-2.80748, 1.5117e-03, -1.93182e-05, 3.79463e-07, -1.27953e-09),
    9: (-0.381122, 1.92672e-05, 2.36355e-05, -5.76293e-06, 5.76364e-07),
    14: (0.0, 5.48957e-05, 4.0048e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (25.31776, 0.8, (1.92286, 20.9)),  # 1
        (18.23858, 2.9, (1.7725, 49.6)),
        (141.436, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.92627, 1.4714, None),  # 5
        (8.2892, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.63999, 2.45, (1.80139, 45.4)),
        (11.40598, 0.5, (1.92286, 20.9)),  # 10
        (4.08736, 0.48, None),
        (11.58038, 1.5, (1.8042, 46.5)),
        (-46.42335, d13, None),
        (16.70893, 1.7, (1.8061, 40.7)),
        (-271.1035, d15, None),  # 15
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
