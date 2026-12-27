"""US9500840B2/embodiment-2: zoom lens, 14 elements, 4.842 to 16.969 mm, f/1.45 to 2.37. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d4, d10, d21, d23, d27
    1: (4.8416, 1.45115, 42.9872, 0.3, 26.617, 2.8868, 3.9749, 0.648895),
    2: (9.0334, 1.78939, None, 8.5486, 10.1991, 6.5202, 4.5711, 0.65737),
    3: (16.9694, 2.36977, None, 17.737, 1.0506, 13.6584, 4.7384, 0.633135),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 1.43776e-07, -1.51162e-09, 5.23347e-11, -3.7867e-13, 8.71391e-16, 0.0, 0.0),
    5: (0.0, -3.45713e-05, 2.53421e-08, 1.6376e-09, -1.75003e-11, 6.18789e-14, 0.0, 0.0),
    6: (-0.16215, -7.68132e-05, -9.78708e-07, 4.77805e-09, -9.32047e-11, -9.48778e-13, 0.0, 0.0),
    11: (-0.127096, -6.29003e-05, 1.52562e-06, -7.32547e-08, 1.7392e-09, -8.70142e-12, 0.0, 0.0),
    12: (0.0, 4.92469e-06, 1.3433e-06, -3.71399e-08, 5.09651e-10, 7.3485e-12, 0.0, 0.0),
    20: (0.0, -2.37428e-04, 8.45976e-07, -4.47191e-07, 2.22251e-08, -1.12689e-09, 4.2443e-12, 0.0),
    21: (0.0, 4.48928e-05, -2.62355e-06, 3.6147e-07, -5.75829e-08, 2.58409e-09, -5.77655e-11, 0.0),
    22: (0.0, -3.47958e-04, 4.96087e-05, -3.79526e-06, 1.74147e-07, -3.10481e-09, -1.47219e-11, 1.04795e-12),
    23: (0.0, -4.73304e-04, 5.72523e-05, -4.11121e-06, 1.82569e-07, -3.04917e-09, -1.77742e-11, 1.07427e-12),
    24: (0.0, -9.96949e-04, 5.99831e-05, -1.82488e-06, 3.525e-08, -4.50624e-10, 2.2228e-12, 2.7646e-13),
}  # fmt: skip


def rows(d4, d10, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.5655, 2.0, (1.83481, 42.7)),  # 1
        (-150.0, 0.01, (1.56732, 42.8)),
        (-150.0, 1.0, (1.805, 41)),
        (-393.7505, d4, None),
        (138.8296, 1.0, (1.805, 41)),  # 5
        (8.8975, 5.57, None),
        (-27.5037, 0.45, (1.59282, 68.6)),
        (67.095, 0.15, None),
        (24.5571, 1.8, (2.00272, 19.3)),
        (142.0965, d10, None),  # 10
        (12.3145, 2.575, (1.60602, 57.4)),
        (-111.2041, 1.0, None),
        (9.3531, 2.615, (1.7725, 49.6)),
        (53.578, 0.01, (1.56732, 42.8)),
        (53.578, 0.3, (1.74077, 27.8)),  # 15
        (6.5315, 2.86, None),
        (0.0, 1.7, None),  # 17: stop
        (-11.623, 0.4, (1.75211, 25)),
        (-33.4589, 0.15, None),
        (18.1245, 2.51, (1.55189, 71.5)),  # 20
        (-10.4029, d21, None),
        (14.1254, 1.4, (1.6345, 23.9)),
        (57.6179, d23, None),
        (-34.8551, 0.6, (1.6345, 23.9)),
        (353.9592, 0.4, None),  # 25
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d27, None),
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
