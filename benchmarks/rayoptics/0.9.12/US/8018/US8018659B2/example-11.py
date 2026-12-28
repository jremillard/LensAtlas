"""US8018659B2/example-11: zoom lens, 13 elements, 6.061 to 29.957 mm, f/3.64 to 5.9. RayOptics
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
    1: (6.06124, 3.6364, 36.7, 0.59769, 8.88866, 6.82073, 3.98911, 4.96853),
    2: (13.53624, 3.9517, 15.5, 5.73203, 3.77014, 5.76455, 4.58771, 5.41533),
    3: (29.95741, 5.9, 7.2, 8.08721, 1.3989, 1.19484, 13.08294, 1.50088),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3278, 2.9173e-06, -2.0925e-06, 4.253e-08),
    6: (0.0479, 4.8113e-05, -1.1149e-05, 3.7818e-07),
    7: (-0.0187, -7.3529e-06, -6.6541e-07, -1.3661e-08),
    11: (-0.8871, 5.3951e-05, 5.7536e-06, 6.4825e-09),
    16: (-0.5942, -6.8115e-05, 1.0907e-07, 7.412e-08),
    17: (-0.7628, 4.5611e-04, -1.0355e-05, 3.5572e-07),
    21: (-0.7169, 2.7279e-05, -5.1868e-06, 1.8491e-08),
}  # fmt: skip


def rows(d9, d14, d15, d20, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (157.708, 1.0, (2.0033, 28.27)),  # 1
        (13.4226, 1.7, None),
        (0.0, 9.8, (2.14352, 17.7)),
        (0.0, 0.2, None),
        (35.382, 2.5, (1.7432, 49.34)),  # 5
        (-13.8568, 0.1, (1.63494, 23.22)),
        (-24.8919, 0.15, None),
        (18.7117, 1.8, (1.816, 46.62)),
        (-989.9236, d9, None),
        (-35.1124, 0.5, (1.83481, 42.71)),  # 10
        (11.271, 1.1, None),
        (-16.1577, 0.5, (1.8061, 40.92)),
        (9.1476, 1.3, (1.94595, 17.98)),
        (137.031, d14, None),
        (0.0, d15, None),  # 15: stop
        (6.0346, 2.5, (1.83481, 42.71)),
        (-20.8366, 0.15, None),
        (13.2227, 1.6, (1.6968, 55.53)),
        (-21.0493, 0.5, (2.00069, 25.46)),
        (4.2655, d20, None),  # 20
        (10.9804, 1.6, (1.5254, 56.25)),
        (-232.4414, d22, None),
        (-362.5642, 0.6, (2.043, 39)),
        (14.2643, 3.0, (1.51742, 52.43)),
        (-10.6048, 0.6, None),  # 25
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.7993, None),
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
