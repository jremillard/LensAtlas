"""US7006302B2/example-13: zoom lens, 7 elements, 7.949 to 23.849 mm, f/3.31 to 4.45. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (7.949, 3.31, 30.32, 19.52, 3.22, 3.83),
    2: (15.0, 3.59, 16.59, 6.94, 9.33, 4.0),
    3: (23.849, 4.45, 10.5, 2.2, 18.17, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.992, -3.65766e-05, 2.62458e-07, 3.33132e-08, 2.43049e-09),
    4: (3089.485, -1.96439e-04, -2.86122e-06, 1.6372e-07, 5.06912e-10),
    6: (-0.131, 3.45366e-05, -3.02117e-06, 0.0, 0.0),
    7: (0.0, 1.96643e-04, -2.38883e-06, -3.81744e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.196, 1.2, (1.72647, 54.94)),  # 1
        (7.9, 3.23, None),
        (32.21, 2.4, (1.847, 24)),
        (345.667, d4, None),
        (0.0, 0.8, None),  # 5: stop
        (9.306, 2.0, (1.77902, 48.33)),
        (207.814, 0.1, None),
        (15.087, 2.4, (1.79437, 42.61)),
        (-9.822, 2.91, (1.72737, 28.16)),
        (4.71, 1.3, None),  # 10
        (8.637, 1.5, (1.7988, 39.86)),
        (12.918, d12, None),
        (41.673, 2.0, (1.80825, 35.09)),
        (-64.206, d14, None),
        (0.0, 0.96, (1.54771, 62.84)),  # 15
        (0.0, 0.6, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
