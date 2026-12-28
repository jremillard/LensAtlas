"""US9097881B2/example-4: zoom lens, 12 elements, 10.3 to 29.1 mm, f/3.63 to 5.83. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d18, d23
    1: (10.3, 3.63, 40.12, 23.6823, 0.96721, 18.49472),
    2: (17.3, 4.35, 25.59, 9.7015, 1.02197, 26.58717),
    3: (29.1, 5.83, 15.78, 1.44017, 0.99017, 40.52334),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3204, -4.72344e-06, 1.65253e-07, -1.4879e-09, -9.66922e-13),
    9: (0.0, -1.27907e-05, -7.54124e-08, 0.0, 0.0),
    23: (-7.2766, 6.20471e-05, 5.84177e-07, -2.35856e-09, 0.0),
}  # fmt: skip


def rows(d8, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (21.1624, 1.3, (1.851348, 40.1)),  # 1
        (9.1533, 5.6715, None),
        (183.3314, 1.0, (1.882997, 40.76)),
        (16.4545, 1.9218, None),
        (22.9775, 2.0, (1.84666, 23.78)),  # 5
        (38.6113, 0.2, None),
        (19.9798, 2.0, (1.80809, 22.79)),
        (43.9471, d8, None),
        (18.8319, 0.8, (1.83441, 37.28)),
        (10.9539, 2.0, (1.729157, 54.66)),  # 10
        (58.3204, 4.45228, None),
        (0.0, 1.85, None),  # 12: stop
        (20.4401, 1.7293, (1.48749, 70.4)),
        (-55.3404, 1.5, None),
        (33.397, 1.85, (1.6172, 54.01)),  # 15
        (-18.7603, 1.0, (1.755199, 27.51)),
        (-59.2931, 0.6, None),
        (0.0, d18, None),
        (-83.0798, 0.8, (1.8061, 40.94)),
        (13.0017, 1.3, (1.6779, 55.4)),  # 20
        (24.8837, 1.358, None),
        (-266.4009, 1.15, (1.73077, 40.51)),
        (-38.714, d23, None),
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
