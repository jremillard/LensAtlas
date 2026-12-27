"""US11933952B2/example-5: zoom lens, 22 elements, 20.65 to 49.77 mm, f/2.76 to 2.75. RayOptics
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
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d17, d24, d30
    1: (20.65, 2.76, 49.8, 18.28, 28.96, 1.5, 14.52),
    2: (24.63, 2.76, None, 11.5, 26.93, 12.07, 12.76),
    3: (29.36, 2.76, None, 7.4, 22.68, 22.8, 10.38),
    4: (49.77, 2.75, None, 4.81, 0.95, 56.19, 1.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.0150498e-06, -5.7179628e-10, 1.5575834e-13, -6.394528e-18),
    3: (0.0, -9.3752002e-07, 2.1079163e-10, 1.9556263e-13, -1.6980326e-16),
    16: (0.0, 4.7279292e-07, 4.1550744e-11, 1.9137696e-13, -5.0303114e-17),
    40: (0.0, 3.4773531e-06, 1.5790207e-09, -3.8694631e-12, 5.7228925e-15),
}  # fmt: skip


def rows(d15, d17, d24, d30):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.7778, 1.99, (1.72916, 54.68)),  # 1
        (36.2146, 19.68, None),
        (577.0622, 1.99, (1.738, 32.33)),
        (95.1814, 10.81, None),
        (-95.6803, 2.01, (1.6956, 59.05)),  # 5
        (-284.853, 4.16, (1.80518, 25.46)),
        (-99.0506, 1.38, None),
        (-84.1693, 1.99, (1.48563, 85.19)),
        (2238.1411, 0.97, None),
        (374.9417, 7.09, (1.61266, 44.46)),  # 10
        (-98.7373, 0.12, None),
        (129.7476, 1.5, (1.84666, 23.78)),
        (88.3782, 6.7, None),
        (92.4493, 1.49, (1.72825, 28.46)),
        (59.4967, d15, None),  # 15
        (151.9165, 3.58, (1.883, 40.76)),
        (0.0, d17, None),
        (365.6138, 4.23, (1.55232, 63.46)),
        (-99.3381, 1.53, (1.85, 27.03)),
        (-284.5116, 0.11, None),  # 20
        (85.1456, 4.03, (1.497, 81.61)),
        (1083.7656, 12.06, None),
        (88.0518, 5.88, (1.497, 81.61)),
        (-189.1913, d24, None),
        (0.0, 2.09, None),  # 25: stop
        (74.4604, 4.74, (1.84666, 23.78)),
        (-50.0784, 1.0, (1.8485, 43.79)),
        (67.599, 4.96, None),
        (-37.1247, 1.0, (1.90043, 37.37)),
        (-401.4263, d30, None),  # 30
        (210.969, 0.99, (1.8485, 43.79)),
        (42.8396, 9.61, (1.59282, 68.62)),
        (-46.4617, 0.92, None),
        (56.4293, 9.89, (1.497, 81.61)),
        (-54.5764, 0.34, None),  # 35
        (52.3778, 3.64, (1.55298, 55.07)),
        (133.1397, 3.78, None),
        (-113.6893, 1.49, (1.8, 29.84)),
        (41.1554, 5.7, (1.437, 95.1)),
        (-672.3275, 46.62, None),  # 40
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
