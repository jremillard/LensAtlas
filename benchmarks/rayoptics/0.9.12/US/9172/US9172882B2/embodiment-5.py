"""US9172882B2/embodiment-5: zoom lens, 26 elements, 1 to 2.716 mm, f/2.92 to 2.91. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d20, d27, d29, d37, d39, d43
    1: (
        1.0002,
        2.91935,
        17.0206,
        0.0209,
        0.5832,
        0.1008,
        0.0989,
        0.0294,
        0.1651,
        0.0684,
        0.2764,
        0.269333,
    ),
    2: (
        1.6482,
        2.91743,
        None,
        0.2954,
        0.2821,
        0.1264,
        0.0999,
        0.0611,
        0.1334,
        0.1247,
        0.22,
        0.269471,
    ),
    3: (
        2.716,
        2.91243,
        None,
        0.5341,
        0.0209,
        0.1265,
        0.1224,
        0.0147,
        0.1799,
        0.2244,
        0.1204,
        0.269391,
    ),
}


def rows(d6, d16, d18, d20, d27, d29, d37, d39, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.6041, 0.0335, (1.92286, 20.9)),  # 1
        (1.137, 0.0001, (1.514, 42.8)),
        (1.137, 0.1171, (1.497, 81.6)),
        (-22.5032, 0.0028, None),
        (1.0191, 0.1, (1.497, 81.6)),  # 5
        (5.5547, d6, None),
        (6.9757, 0.0324, (1.92286, 20.9)),
        (-2.733, 0.0001, (1.514, 42.8)),
        (-2.733, 0.0223, (1.70154, 41.1)),
        (0.5281, 0.0994, None),  # 10
        (-4.2229, 0.0223, (1.53172, 48.8)),
        (0.5948, 0.0001, (1.514, 42.8)),
        (0.5948, 0.0615, (1.92286, 20.9)),
        (2.3428, 0.1019, None),
        (-0.8688, 0.0223, (1.70154, 41.1)),  # 15
        (-2.9908, d16, None),
        (1.0682, 0.0828, (1.713, 53.9)),
        (-1.2665, d18, None),
        (-0.6809, 0.0181, (1.744, 44.8)),
        (-1.3112, d20, None),  # 20
        (0.0, 0.0209, None),  # 21: stop
        (1.0867, 0.0728, (1.59349, 67)),
        (-0.9382, 0.0014, None),
        (0.6041, 0.0938, (1.497, 81.6)),
        (-0.7204, 0.0001, (1.514, 42.8)),  # 25
        (-0.7204, 0.0167, (1.92286, 20.9)),
        (4.1245, d27, None),
        (3.6413, 0.0181, (1.63854, 55.4)),
        (0.6144, d29, None),
        (-2.2863, 0.0767, (1.84666, 23.8)),  # 30
        (-0.2694, 0.0001, (1.56732, 42.8)),
        (-0.2694, 0.0153, (1.8061, 33.3)),
        (0.8825, 0.0311, None),
        (-2.3342, 0.0139, (1.8061, 33.3)),
        (1.4771, 0.0598, None),  # 35
        (-73.6366, 0.0453, (1.8042, 46.5)),
        (-0.8104, d37, None),
        (1.2124, 0.0879, (1.78472, 25.7)),
        (-1.2938, d39, None),
        (-0.9876, 0.0223, (1.8061, 33.3)),  # 40
        (0.8526, 0.0056, None),
        (0.5675, 0.1373, (1.5168, 64.2)),
        (-2.2986, d43, None),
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
