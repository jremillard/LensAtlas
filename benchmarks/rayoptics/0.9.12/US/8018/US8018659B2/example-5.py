"""US8018659B2/example-5: zoom lens, 14 elements, 5.005 to 24.993 mm, f/3.63 to 5.9. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d20, d22
    1: (5.00516, 3.6331, 43.4, 0.79553, 8.47749, 6.09817, 3.1829, 4.37407),
    2: (11.17413, 3.951, 19.0, 5.59358, 3.69199, 5.31356, 2.9804, 5.3152),
    3: (24.99304, 5.9, 8.6, 7.88345, 1.3896, 1.19254, 10.95933, 1.5035),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0498, -1.3925e-04, 2.8042e-07, -1.1379e-08),
    7: (0.0272, -5.4638e-05, 1.9698e-06, -1.6771e-08),
    8: (0.0936, -1.122e-04, 1.6578e-06, 8.9828e-08),
    9: (0.5504, 1.1911e-04, 4.691e-06, -9.1582e-08),
    11: (-0.8331, 2.2507e-04, -7.1701e-07, 1.4359e-06),
    16: (-0.5705, 2.6285e-04, 1.6592e-05, -1.1215e-07),
    17: (-0.7197, 6.4343e-04, 2.192e-05, 8.2869e-07),
    21: (-0.7247, -3.417e-04, 1.6958e-05, -1.9597e-06),
    25: (0.0433, -9.4693e-04, 9.5646e-05, -4.1316e-06),
}  # fmt: skip


def rows(d9, d14, d15, d20, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.8438, 1.0, (2.14352, 17.77)),  # 1
        (11.8544, 2.8, None),
        (-29.7268, 9.8, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (17.3005, 2.7, (1.7552, 27.51)),  # 5
        (-47.1388, 0.15, None),
        (13.0396, 3.0, (1.8061, 40.92)),
        (-36.7988, 0.1, (1.67, 19.3)),
        (91.5078, d9, None),
        (-78.7741, 0.5, (1.83481, 42.71)),  # 10
        (10.2672, 1.1, None),
        (-14.0949, 0.5, (1.72916, 54.68)),
        (8.2918, 1.3, (1.94595, 17.98)),
        (27.254, d14, None),
        (0.0, d15, None),  # 15: stop
        (7.6801, 3.9828, (1.83481, 42.71)),
        (-64.274, 0.15, None),
        (8.2756, 2.1, (1.6968, 55.53)),
        (-14.4365, 0.5, (2.00069, 25.46)),
        (5.9078, d20, None),  # 20
        (8.7416, 1.5, (1.5254, 56.25)),
        (24.6527, d22, None),
        (81.082, 0.6, (2.14352, 17.77)),
        (10.8703, 3.1, (1.48749, 70.23)),
        (-8.3023, 0.6, None),  # 25
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.4999, None),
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
