"""US9158092B2/embodiment-1: zoom lens, 14 elements, 45.168 to 167.238 mm, f/4.16 to 5.84.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (45.1684, 4.15704, 13.5369, 1.9704, 25.7814, 2.9764, 23.0885, 1.6369, 14.602537),
    2: (87.7062, 5.44688, 6.8993, 15.2517, 12.5001, 6.2268, 17.7935, 3.6816, 14.601138),
    3: (167.2377, 5.83639, 3.6302, 26.9947, 0.7571, 2.1414, 19.9087, 5.6518, 14.598947),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -8.988e-06, -4.12e-08, 1.296e-10, -1.179e-11),
    12: (0.0, 1.415e-05, -1.888e-08, -1.017e-09, -3.781e-12),
    17: (0.0, -1.875e-05, -7.53e-08, 2.312e-10, 1.938e-13),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.277, 4.2, (1.48749, 70.4)),  # 1
        (0.0, 0.2, None),
        (38.426, 1.2, (1.801, 35)),
        (23.093, 6.0, (1.497, 81.6)),
        (139.112, d5, None),  # 5
        (400.0, 0.6, (1.8045, 39.6)),
        (12.142, 2.0, (1.92286, 20.9)),
        (25.5, 1.81, None),
        (-43.775, 0.6, (1.8042, 46.5)),
        (67.773, d10, None),  # 10
        (17.735, 4.2, (1.80755, 40.9)),
        (-396.274, 2.0, None),
        (0.0, 1.7, None),  # 13: stop
        (75.477, 0.6, (1.90366, 31.3)),
        (11.835, 3.2, (1.497, 81.6)),  # 15
        (55.716, 0.76, None),
        (21.353, 3.6, (1.5825, 59.4)),
        (-21.353, 0.6, (1.7552, 27.5)),
        (-34.727, d19, None),
        (44.246, 0.5, (1.72916, 54.7)),  # 20
        (15.083, d21, None),
        (-16.274, 0.7, (1.72916, 54.7)),
        (-74.534, d23, None),
        (-147.971, 3.0, (1.84666, 23.8)),
        (-23.425, d25, None),  # 25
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
