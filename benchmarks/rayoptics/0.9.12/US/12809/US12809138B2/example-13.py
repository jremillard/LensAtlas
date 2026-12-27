"""US12809138B2/example-13: zoom lens, 10 elements, 14.42 to 29.1 mm, f/4.1 to 6.28. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19
    1: (14.42, 4.1, 43.44, 16.17, 2.79, 3.84),
    2: (20.24, 5.06, None, 8.48, 0.79, 13.52),
    3: (29.1, 6.28, None, 0.8, 2.42, 19.58),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.14002e-04, 1.79201e-06, -9.57523e-09),
    4: (0.0, -1.76654e-04, 1.8962e-06, -1.42839e-08),
    18: (0.0, 9.49757e-04, 5.59399e-06, -2.76077e-07),
    19: (0.0, 8.99649e-04, 3.06165e-06, -1.04329e-07),
}  # fmt: skip


def rows(d8, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (206.545, 1.3, (1.72916, 54.7)),  # 1
        (11.33, 4.19, None),
        (62.888, 1.81, (1.5311, 55.9)),
        (20.219, 0.8, None),
        (24.916, 2.72, (1.90043, 37.4)),  # 5
        (-390.408, 2.23, None),
        (-25.898, 1.02, (1.43875, 94.7)),
        (-47.695, d8, None),
        (18.212, 1.4, (1.6968, 55.5)),
        (63.288, 2.25, None),  # 10
        (0.0, 0.8, None),  # 11: stop
        (11.731, 2.68, (1.53775, 74.7)),
        (-13.536, 0.17, None),
        (-12.668, 1.5, (1.57099, 50.8)),
        (6.966, 0.63, None),  # 15
        (8.05, 3.16, (1.43875, 94.7)),
        (-26.152, d17, None),
        (-12.552, 1.5, (1.5311, 55.9)),
        (-21.575, d19, None),
        (-28.27, 2.55, (1.497, 81.5)),  # 20
        (-19.416, 16.1, None),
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
