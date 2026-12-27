"""US8736972B2/example-4: zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.54 to 5.29. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d17, d20
    1: (2.96, 3.54, 55.41, 13.22754, 3.51517, 3.88606),
    2: (4.1, 4.3, None, 9.20338, 8.42539, 3.0),
    3: (6.96, 5.29, None, 1.24966, 9.43976, 9.93936),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.9198e-04, -1.96234e-05, 1.86478e-07, -6.98907e-10),
    2: (0.0, 9.36261e-04, 1.883e-05, -9.38647e-07, 8.65219e-09),
    9: (0.0, -6.00443e-05, 1.9704e-06, 0.0, 0.0),
    11: (0.0, -2.77742e-04, -1.89349e-06, 0.0, 0.0),
    21: (0.0, -1.67697e-03, 9.66606e-05, -5.75704e-06, 1.20602e-07),
}  # fmt: skip


def rows(d9, d17, d20):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.3318, 0.8, (1.851348, 40.1)),  # 1
        (6.776, 2.8, None),
        (15.7352, 0.6, (1.883, 40.8)),
        (9.3516, 1.54, None),
        (0.0, 7.5, (1.804, 46.57)),  # 5
        (0.0, 1.0, None),
        (-11.7332, 1.85, (1.883, 40.8)),
        (38.2677, 2.2, (1.821145, 24.05)),
        (-14.726, d9, None),
        (0.0, 0.3, None),  # 10: stop
        (6.0463, 2.0, (1.58313, 59.46)),
        (-21.82, 0.8, None),
        (11.512, 2.0, (1.496997, 81.6)),
        (-5.8738, 0.55, (1.834001, 37.34)),
        (5.9946, 0.73, None),  # 15
        (15.2923, 0.94, (1.693504, 53.34)),
        (-33.0389, d17, None),
        (17.8239, 2.36, (1.496997, 81.6)),
        (-9.7954, 0.52, (1.69895, 30.05)),
        (-21.6183, d20, None),  # 20
        (14.3485, 1.28, (1.5311, 55.91)),
        (-85.1654, 0.5, None),
        (0.0, 0.2, (1.5168, 64.19)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.5168, 64.19)),  # 25
        (0.0, 0.4, None),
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
