"""US9588324B2/example-7: zoom lens, 14 elements, 12.4 to 35.71 mm, f/1.8 to 2.42. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d3, d8, d10, d19, d25
    1: (12.4, 1.8, 45.89, 0.5, 5.49, 9.28, 3.67, 0.5),
    2: (21.65, 2.2, None, 8.07, 4.17, 4.43, 2.34, 7.1),
    3: (35.71, 2.42, None, 11.8, 3.5, 0.85, 0.89, 17.33),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 1.94028e-05, -3.65147e-08, 2.4288e-11),
    5: (0.0, -5.45404e-06, 4.40518e-08, 0.0),
    9: (0.0, 1.36061e-05, 9.16295e-08, 0.0),
    11: (0.0, -1.03446e-05, 2.17942e-08, -3.82013e-11),
    12: (0.0, 2.94461e-05, -2.63599e-08, 0.0),
    19: (0.0, 1.2953e-04, 4.40349e-08, 1.17715e-09),
    25: (0.0, -6.86053e-05, 1.48065e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d10, d19, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (38.579, 1.2, (1.92286, 20.88)),  # 1
        (28.391, 6.77, (1.72916, 54.68)),
        (260.742, d3, None),
        (-254.753, 0.7, (1.85135, 40.1)),
        (13.117, 5.89, None),  # 5
        (173.291, 3.2, (1.94595, 17.98)),
        (-27.008, 0.7, (1.83481, 42.71)),
        (-185.4, d8, None),
        (-16.0, 0.7, (1.85135, 40.1)),
        (-33.17, d10, None),  # 10
        (20.732, 7.0, (1.7432, 49.34)),
        (-31.687, 1.0, None),
        (0.0, 1.0, None),  # 13: stop
        (22.248, 6.39, (1.58313, 59.38)),
        (-16.656, 0.7, (1.92286, 20.88)),  # 15
        (177.449, 2.0, None),
        (-9100.541, 0.7, (1.85135, 40.1)),
        (18.293, 7.0, (1.58313, 59.38)),
        (-17.226, d19, None),
        (-23.885, 2.38, (1.94595, 17.98)),  # 20
        (-17.364, 1.39, None),
        (-42.826, 1.8, (1.63493, 23.89)),
        (-21.908, 1.46, None),
        (-14.714, 0.8, (1.85135, 40.1)),
        (-240.607, d25, None),  # 25
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
