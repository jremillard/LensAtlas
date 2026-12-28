"""US8018659B2/example-2: zoom lens, 12 elements, 6.052 to 29.942 mm, f/3.62 to 5.99. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (6.05208, 3.6157, 37.7, 0.75667, 8.0718, 6.03497, 2.8491, 4.19091),
    2: (13.55155, 3.7189, 14.7, 5.82465, 3.11695, 5.73281, 2.63714, 4.62924),
    3: (29.94187, 5.9893, 7.2, 7.54587, 1.2844, 1.16377, 10.406, 1.50508),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.041, 9.1093e-05, -8.5914e-07, 4.4127e-09),
    5: (-0.0773, -9.7118e-05, 2.4199e-07, -4.5197e-09),
    8: (-0.8913, -2.9868e-04, 4.4157e-05, -1.4936e-06),
    13: (-0.5894, -1.9802e-04, 1.2496e-05, -1.4038e-06),
    14: (-0.7744, 8.1519e-04, -1.5789e-05, -8.8242e-07),
    18: (-1.0392, -1.5744e-04, 2.3284e-05, -9.2861e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22.3238, 9.8, (2.14352, 17.77)),  # 1
        (0.0, 0.2, None),
        (34.3707, 1.8, (1.7432, 49.34)),
        (-27.66, 0.15, None),
        (16.2455, 1.8, (1.8061, 40.92)),  # 5
        (443.7227, d6, None),
        (-36.4769, 0.5, (1.83481, 42.71)),
        (8.8033, 1.1, None),
        (-13.3508, 0.5, (1.7432, 49.34)),
        (9.6375, 1.5, (1.94595, 17.98)),  # 10
        (218.5437, d11, None),
        (0.0, d12, None),  # 12: stop
        (5.4139, 2.5, (1.83481, 42.71)),
        (-13.444, 0.15, None),
        (13.3578, 1.6, (1.6968, 55.53)),  # 15
        (-9.4078, 0.5, (2.00069, 25.46)),
        (3.7083, d17, None),
        (20.2513, 1.6, (1.5254, 56.25)),
        (-35.3212, d19, None),
        (55.8049, 0.6, (2.00069, 25.46)),  # 20
        (14.7895, 2.0, (1.51633, 64.14)),
        (-10.2755, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.5012, None),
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
