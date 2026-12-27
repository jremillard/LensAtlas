"""US9134517B2/example-4: zoom lens, 15 elements, 12.62 to 100.93 mm, f/4.04 to 6.38. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d7, d15, d21, d23
    1: (12.62, 4.04, 45.7, 0.88, 25.2, 2.63, 6.27),
    2: (35.69, 5.22, None, 16.27, 10.67, 5.77, 17.51),
    3: (100.93, 6.38, None, 31.74, 0.5, 11.91, 20.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 2.48501e-05, -1.48446e-07, 2.77348e-10),
    9: (0.039, 1.23777e-05, 3.5194e-08, -5.6221e-10),
    15: (0.0, -1.612e-05, -5.64022e-08, -5.89993e-10),
    16: (-1.018, 2.66707e-05, 1.75697e-07, 0.0),
    17: (0.0, 4.71687e-05, 0.0, 0.0),
    22: (0.0, -1.33323e-04, 0.0, 0.0),
    23: (0.0, -9.95392e-05, -6.5857e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d21, d23):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.0, 1.2, (2.00069, 25.46)),  # 1
        (51.208, 3.47, (1.497, 81.61)),
        (93.167, 0.29, None),
        (58.951, 3.74, (1.72916, 54.68)),
        (299.583, 0.3, None),  # 5
        (42.295, 3.41, (1.6516, 58.55)),
        (116.703, d7, None),
        (1191.958, 1.0, (1.88202, 37.22)),
        (10.778, 4.99, None),
        (-30.0, 1.0, (1.883, 40.76)),  # 10
        (-389.403, 0.3, None),
        (75.913, 3.29, (1.94595, 17.98)),
        (-33.721, 0.69, None),
        (-23.0, 1.0, (1.88202, 37.22)),
        (-46.754, d15, None),  # 15
        (12.817, 3.16, (1.58313, 59.38)),
        (-67.624, 1.0, None),
        (0.0, 2.0, None),  # 18: stop
        (19.745, 1.0, (1.90366, 31.32)),
        (8.219, 3.65, (1.48749, 70.23)),  # 20
        (-28.313, d21, None),
        (3160.225, 1.0, (1.52542, 55.78)),
        (12.4, d23, None),
        (-68.064, 3.71, (1.497, 81.61)),
        (-19.501, 0.3, None),  # 25
        (-63.326, 1.0, (1.90366, 31.32)),
        (-250.27, 2.73, (1.497, 81.61)),
        (-40.0, 12.34, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 30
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
