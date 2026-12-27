"""US8064144B2/table-4: zoom lens, 12 elements, 4.713 to 97.716 mm, f/2.9 to 5.05. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7135, 2.90061, 39.0553, 0.6545, 28.3328, 5.977, 5.8414, 0.370016),
    2: (32.2077, 3.42257, None, 25.5533, 3.0495, 6.9976, 12.05, 0.370014),
    3: (97.7165, 5.05142, None, 32.6164, 1.3091, 25.9569, 1.8838, 0.369139),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-6.51516, 1.8547e-04, -2.94467e-06, 3.17185e-08, 9.46754e-10, -4.06466e-11),
    9: (19.6222, 1.45329e-04, -5.97511e-06, 1.32603e-07, -3.11453e-09, -4.13309e-12),
    16: (0.0, -3.49509e-04, -1.57238e-06, -9.09262e-07, 4.55753e-08, 0.0),
    19: (0.0, -1.00133e-05, 1.18861e-06, -1.20988e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.52425, 1.3, (1.84666, 23.8)),  # 1
        (32.16757, 6.0, (1.497, 81.6)),
        (-474.3644, 0.15, None),
        (31.42311, 3.2, (1.60311, 60.7)),
        (71.93247, d5, None),  # 5
        (85.97154, 0.7, (1.90366, 31.3)),
        (7.7875, 4.7, None),
        (-20.49027, 0.8, (1.66547, 55.2)),
        (31.55131, 0.85, None),
        (20.4961, 2.45, (1.92286, 20.9)),  # 10
        (-33.70458, 0.6, (1.83481, 42.7)),
        (150.0776, d12, None),
        (0.0, 2.3, None),  # 13: stop
        (8.35327, 1.9, (1.6968, 55.5)),
        (53.32427, 2.25, None),  # 15
        (9.98413, 1.58, (1.66547, 55.2)),
        (-21.94441, 0.5, (1.71736, 29.5)),
        (6.46504, d18, None),
        (13.63884, 3.8, (1.60602, 57.4)),
        (-10.92392, 0.6, (1.68893, 31.2)),  # 20
        (-48.40053, d21, None),
        (0.0, 1.5, (1.51633, 64)),
        (0.0, d23, None),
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
