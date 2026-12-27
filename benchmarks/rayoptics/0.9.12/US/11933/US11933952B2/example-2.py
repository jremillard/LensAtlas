"""US11933952B2/example-2: zoom lens, 23 elements, 19.74 to 46.78 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d16, d18, d25, d31
    1: (19.74, 2.76, 51.0, 21.38, 25.23, 1.5, 16.75),
    2: (23.46, 2.76, None, 13.62, 24.5, 12.02, 14.72),
    3: (27.87, 2.76, None, 8.75, 21.51, 22.84, 11.76),
    4: (46.78, 2.76, None, 5.83, 0.66, 57.45, 0.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.4586033e-06, -1.0394013e-09, 2.5170326e-13, -1.4254041e-17),
    3: (0.0, -3.634701e-07, -7.9460493e-11, 1.6305349e-12, -7.0072071e-16),
    17: (0.0, 4.1898578e-07, 9.4106959e-11, 5.3400053e-14, 4.7776641e-17),
    43: (0.0, 3.4257774e-06, 8.0443277e-10, -3.0116784e-12, 2.4584265e-15),
}  # fmt: skip


def rows(d16, d18, d25, d31):
    """Surfaces 1 to 43: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (188.2961, 2.0, (1.8061, 33.27)),  # 1
        (35.8781, 12.47, None),
        (84.5142, 2.68, (1.72916, 54.68)),
        (48.2192, 14.66, None),
        (-97.7775, 2.0, (1.7725, 49.6)),  # 5
        (-299.2576, 0.37, None),
        (-385.1437, 5.08, (1.84666, 23.78)),
        (-96.3493, 5.88, None),
        (-47.4028, 2.0, (1.437, 95.1)),
        (-161.5505, 0.95, None),  # 10
        (303.2806, 8.66, (1.60863, 46.6)),
        (-81.3321, 0.12, None),
        (178.473, 2.5, (1.89286, 20.36)),
        (92.1468, 5.97, None),
        (91.9662, 1.63, (1.6727, 32.18)),  # 15
        (60.9539, d16, None),
        (305.4093, 3.23, (1.883, 40.76)),
        (-513.7363, d18, None),
        (123.2744, 12.51, (1.63246, 63.77)),
        (-62.4574, 2.18, (1.8515, 40.78)),  # 20
        (-268.6121, 0.82, None),
        (76.1308, 3.43, (1.497, 81.61)),
        (204.2613, 3.92, None),
        (210.8688, 4.43, (1.497, 81.61)),
        (-138.7302, d25, None),  # 25
        (0.0, 6.09, None),  # 26: stop
        (124.6604, 5.24, (1.84666, 23.78)),
        (-36.7979, 1.0, (1.883, 40.76)),
        (135.0449, 5.76, None),
        (-42.5489, 1.0, (1.90043, 37.37)),  # 30
        (-650.5453, d31, None),
        (155.3895, 1.24, (1.85545, 36.6)),
        (44.8075, 7.68, (1.55215, 71.99)),
        (-61.6663, 0.79, None),
        (62.8108, 8.67, (1.497, 81.61)),  # 35
        (-55.4069, 4.5, None),
        (118.1316, 2.23, (1.5176, 63.54)),
        (374.9675, 1.45, None),
        (56.0112, 3.77, (1.437, 95.1)),
        (182.3245, 3.78, None),  # 40
        (-79.6282, 2.96, (1.85, 27.03)),
        (58.7664, 5.1, (1.437, 95.1)),
        (-131.1738, 38.66, None),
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
