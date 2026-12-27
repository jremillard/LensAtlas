"""US9134517B2/example-11: zoom lens, 12 elements, 14.29 to 97.89 mm, f/3.9 to 6.46. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d21
    1: (14.29, 3.9, 41.875, 0.5, 12.57, 2.49, 4.26),
    2: (37.41, 5.94, None, 10.08, 5.54, 4.79, 16.54),
    3: (97.89, 6.46, None, 25.35, 0.5, 6.72, 16.25),
}

ASPHERES = {  # surface: K, A4, A6
    12: (-0.012, 0.0, 0.0),
    13: (0.0, -1.4857e-05, 0.0),
    14: (-1.076, 4.13203e-05, 5.55153e-07),
    15: (0.0, 1.20138e-04, 0.0),
    19: (0.0, 7.89666e-05, 0.0),
    20: (0.0, -2.03794e-04, -2.33959e-07),
    21: (0.0, -2.15303e-04, -9.23223e-07),
}  # fmt: skip


def rows(d5, d13, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.087, 1.1, (2.00069, 25.46)),  # 1
        (31.0, 3.81, (1.72916, 54.68)),
        (130.072, 0.15, None),
        (34.318, 3.43, (1.734, 51.47)),
        (163.747, d5, None),  # 5
        (80.474, 0.7, (1.883, 40.8)),
        (10.253, 3.71, None),
        (-30.113, 0.7, (1.83481, 42.71)),
        (182.961, 0.61, None),
        (26.395, 1.94, (1.95906, 17.47)),  # 10
        (-74.362, 1.26, None),
        (-15.37, 0.7, (1.85135, 40.1)),
        (-117.084, d13, None),
        (11.144, 2.57, (1.59201, 67.02)),
        (-36.516, 1.5, None),  # 15
        (0.0, 1.5, None),  # 16: stop
        (14.789, 0.65, (1.90366, 31.32)),
        (6.977, 3.2, (1.51633, 64.14)),
        (-18.162, d19, None),
        (-150.324, 0.7, (1.72903, 54.04)),  # 20
        (11.716, d21, None),
        (-47.206, 3.63, (1.497, 81.61)),
        (-16.557, 12.64, None),
        (0.0, 2.66, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 25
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
