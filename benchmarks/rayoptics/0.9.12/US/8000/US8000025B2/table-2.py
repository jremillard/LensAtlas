"""US8000025B2/table-2: zoom lens, 12 elements, 4.303 to 47.479 mm, f/3.26 to 5.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3028, 3.25644, 41.6709, 0.3128, 15.4915, 3.6304, 4.0336, 0.88476),
    2: (13.8628, 4.28046, None, 8.5714, 4.8361, 3.281, 8.9532, 0.87795),
    3: (47.4786, 5.09375, None, 18.1623, 1.24, 12.838, 2.8539, 0.87433),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.0853, -1.79943e-03, -1.98982e-04, 6.52382e-05, -2.7213e-05, 5.37007e-06, -5.53606e-07, 2.29509e-08),
    20: (0.0, -6.55021e-04, 6.29639e-05, -8.78772e-06, 2.06133e-07, 1.31011e-08, -4.97108e-10, -5.00067e-13),
    21: (0.0, -7.19117e-04, 8.06908e-05, -1.39557e-05, 7.59747e-07, -1.68506e-08, 1.71944e-10, -5.16658e-13),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.953, 0.75, (1.84666, 23.8)),  # 1
        (19.074, 0.01, (1.56732, 42.8)),
        (19.074, 2.847, (1.497, 81.6)),
        (102.599, 0.15, None),
        (19.755, 2.179, (1.72916, 54.7)),  # 5
        (63.585, d6, None),
        (41.656, 0.4, (1.883, 40.8)),
        (5.199, 2.92, None),
        (-29.778, 0.4, (1.7859, 43.9)),
        (12.492, 0.475, None),  # 10
        (10.24, 1.331, (1.94595, 18)),
        (46.298, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (4.304, 1.767, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (8.558, 1.399, (1.80359, 40.8)),
        (46.554, 0.01, (1.56732, 42.8)),
        (46.554, 0.4, (1.84666, 23.8)),
        (5.326, d19, None),
        (11.655, 1.578, (1.51788, 70.1)),  # 20
        (-1903.051, d21, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d23, None),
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
