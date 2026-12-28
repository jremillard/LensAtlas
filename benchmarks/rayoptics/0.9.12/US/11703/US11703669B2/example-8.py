"""US11703669B2/example-8: zoom lens, 14 elements, 4.58 to 138.8 mm, f/2.06 to 4.64. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d24, d27
    1: (4.58, 2.06, 35.77, 0.73, 34.66, 8.97, 2.46),
    2: (35.8, 4.06, 5.27, 32.95, 5.35, 6.31, 14.02),
    3: (138.8, 4.64, 1.36, 44.1, 1.45, 17.7, 1.43),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (58.6609, 6.11275e-06, -4.40214e-07, -3.30553e-09, 0.0, 0.0, 0.0, -1.00462e-16),
    19: (0.0439581, -8.18091e-05, -7.72839e-08, -4.17413e-09, 0.0, 0.0, 0.0, -1.03392e-15),
    20: (42.6112, 7.88559e-05, 6.09073e-07, 1.61937e-09, 0.0, 0.0, 0.0, -2.81668e-15),
    25: (6.24758, -1.29837e-04, -6.26602e-07, -5.42754e-08, 0.0, 0.0, 0.0, 2.97927e-14),
}  # fmt: skip


def rows(d11, d17, d24, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (249.384, 2.01, (1.90525, 35)),  # 1
        (60.403, 7.14, (1.497, 81.5)),
        (-161.211, 0.17, None),
        (52.305, 1.47, (1.95834, 17.5)),
        (57.699, 0.17, None),  # 5
        (48.416, 3.75, (1.497, 81.5)),
        (412.161, 0.17, None),
        (34.013, 1.34, (1.88278, 37.1)),
        (26.858, 0.17, None),
        (27.36, 3.88, (1.497, 81.5)),  # 10
        (71.107, d11, None),
        (66.743, 0.65, (1.95375, 32.3)),
        (7.581, 4.85, None),
        (-12.167, 0.6, (1.70064, 55.2)),
        (33.078, 0.2, None),  # 15
        (23.698, 2.16, (1.96272, 18.2)),
        (-48.167, d17, None),
        (0.0, 1.52, None),  # 18: stop
        (10.082, 4.45, (1.53775, 74.7)),
        (-58.411, 1.06, None),  # 20
        (27.948, 2.68, (1.88413, 28.4)),
        (9.049, 0.49, None),
        (14.345, 1.72, (1.55787, 44.9)),
        (-317.043, d24, None),
        (18.212, 4.5, (1.55332, 71.7)),  # 25
        (-8.149, 4.41, (1.61314, 37.2)),
        (-28.273, d27, None),
        (0.0, 1.05, (1.51633, 64.1)),
        (0.0, 3.0, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
