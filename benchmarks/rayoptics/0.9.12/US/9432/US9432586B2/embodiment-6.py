"""US9432586B2/embodiment-6: zoom lens, 8 elements, 14.489 to 40.532 mm, f/3.64 to 5.83. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (14.4891, 3.64044, 39.9487, 22.799, 1.7859, 8.0712, 14.21114),
    2: (24.2335, 5.20117, None, 9.0451, 4.5762, 13.0447, 14.200664),
    3: (40.5318, 5.82525, None, 0.82, 8.3453, 21.3518, 14.201129),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.68661, 1.44302e-04, 2.63758e-07, -4.46067e-09, 3.62473e-11),
    4: (-1.6869, -1.47342e-05, -7.88699e-08, 1.80175e-09, -1.76479e-11),
    5: (0.0407085, -3.95405e-05, 4.6169e-06, -2.21353e-07, 4.44629e-09),
    6: (0.0, 2.04089e-05, 4.63968e-06, -2.39904e-07, 5.04869e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (179.4929, 0.8, (1.6968, 55.5)),  # 1
        (10.605, 4.6586, None),
        (17.94, 2.2893, (1.6355, 23.9)),
        (29.7554, d4, None),
        (12.6537, 2.0441, (1.80755, 40.9)),  # 5
        (-124.3238, 1.0225, None),
        (0.0, 2.1283, None),  # 7: stop
        (-35.0453, 0.5, (1.8061, 33.3)),
        (8.5657, 2.6552, (1.48749, 70.4)),
        (-14.0803, 1.0, None),  # 10
        (29.6413, 1.5, (1.8042, 46.5)),
        (239.6577, d12, None),
        (-88.7001, 0.6, (1.68893, 31.2)),
        (14.9485, d14, None),
        (47.3053, 3.4948, (1.90366, 31.3)),  # 15
        (-78.4668, d16, None),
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
