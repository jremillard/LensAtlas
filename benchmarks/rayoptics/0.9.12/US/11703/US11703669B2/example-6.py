"""US11703669B2/example-6: zoom lens, 14 elements, 4.68 to 140.11 mm, f/2.06 to 4.64. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d11, d17, d24, d27, d29
    1: (4.68, 2.06, 35.2, 0.57, 43.31, 12.97, 4.73, 0.99384),
    2: (42.83, 4.06, 4.41, 29.98, 6.18, 7.55, 17.87, 1.00499),
    3: (140.11, 4.64, 1.35, 37.34, 1.44, 19.07, 3.74, 0.940948),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    12: (45.5044, -2.23074e-06, -3.29714e-07, -3.30553e-09, 0.0, 0.0, 0.0, -3.94506e-17),
    19: (-0.0602098, -6.97267e-05, -3.78488e-07, -4.17413e-09, 0.0, 0.0, 0.0, -4.0912e-16),
    20: (16.3338, 7.00577e-05, -1.09817e-07, 1.61937e-09, 0.0, 0.0, 0.0, -4.45716e-16),
    25: (8.32144, -1.06272e-04, -3.79508e-07, -5.42754e-08, 0.0, 0.0, 0.0, 2.41326e-14),
}  # fmt: skip


def rows(d11, d17, d24, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141.365, 1.75, (1.90525, 35)),  # 1
        (49.187, 5.88, (1.51556, 78.9)),
        (-322.229, 0.17, None),
        (51.07, 1.01, (1.82856, 22)),
        (58.195, 0.17, None),  # 5
        (54.796, 2.91, (1.49048, 83)),
        (442.754, 0.17, None),
        (33.946, 1.03, (1.70537, 35.1)),
        (28.339, 0.17, None),
        (28.248, 3.74, (1.48952, 83.1)),  # 10
        (103.485, d11, None),
        (61.742, 0.52, (1.95375, 32.3)),
        (8.019, 4.89, None),
        (-14.12, 1.6, (1.69963, 55.3)),
        (28.617, 0.37, None),  # 15
        (22.952, 2.05, (1.9457, 17.9)),
        (-95.051, d17, None),
        (0.0, 1.6, None),  # 18: stop
        (9.838, 4.38, (1.53775, 74.7)),
        (-48.741, 1.72, None),  # 20
        (25.174, 1.23, (1.96866, 30.6)),
        (8.82, 1.2, None),
        (14.561, 3.41, (1.62833, 46)),
        (106.645, d24, None),
        (20.47, 4.51, (1.55332, 71.7)),  # 25
        (-7.686, 1.8, (1.6222, 42.7)),
        (-28.127, d27, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d29, None),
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
