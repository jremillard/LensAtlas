"""US10254519B2/example-4: zoom lens, 17 elements, 115.93 to 174.15 mm, f/3.8 to 5.71. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d13, d22, d27, d31
    1: (115.93, 3.8, 10.29, 24.949, 30.219, 15.815, 38.518636),
    2: (174.15, 5.71, None, 24.979, 2.532, 5.756, 76.263224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-1.0509, -1.50426e-07, 1.75966e-09, -1.52697e-11, 3.52037e-14),
}  # fmt: skip


def rows(d13, d22, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (6376.5923, 4.428, (1.72916, 54.61)),  # 1
        (-128.2117, 0.2, None),
        (102.7234, 9.148, (1.603, 65.44)),
        (-63.2808, 1.0, (1.80518, 25.45)),
        (744.5864, 0.2, None),  # 5
        (60.4723, 5.272, (1.744, 44.81)),
        (308.9542, 3.27, None),
        (-76.5992, 1.0, (1.64, 60.2)),
        (61.2952, 2.164, None),
        (4222.7376, 4.111, (1.84666, 23.78)),  # 10
        (-58.0587, 0.2, None),
        (-130.682, 1.0, (1.7725, 49.62)),
        (71.4489, d13, None),
        (261.5468, 3.751, (1.59319, 67.9)),
        (-63.3134, 0.755, None),  # 15
        (-77.7049, 4.739, (1.603, 65.44)),
        (-24.2435, 2.329, (1.85026, 32.35)),
        (-36.1636, 1.0, None),
        (0.0, 3.401, None),  # 19: stop
        (-43.412, 3.116, (1.84666, 23.78)),  # 20
        (-26.6018, 1.0, (1.6779, 55.35)),
        (75.2323, d22, None),
        (55.1799, 5.0, (1.59255, 67.86)),
        (-270.1302, 2.293, None),
        (165.7491, 10.749, (1.63854, 55.34)),  # 25
        (-31.0516, 3.516, (1.84666, 23.78)),
        (-72.1497, d27, None),
        (-142.2048, 5.236, (1.80518, 25.45)),
        (-38.0134, 2.703, None),
        (-33.9659, 1.0, (1.8061, 40.97)),  # 30
        (88.2424, d31, None),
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
