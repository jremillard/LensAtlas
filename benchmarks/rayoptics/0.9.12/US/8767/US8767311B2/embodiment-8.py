"""US8767311B2/embodiment-8: zoom lens, 7 elements, 3.95 to 10.86 mm, f/2.89 to 6.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d14, d16, d18
    1: (3.95, 2.89, 38.49, 6.18, 0.5, 1.63, 0.13),
    2: (6.6, 4.29, None, 3.59, 2.33, 0.75, 1.76),
    3: (10.86, 6.02, None, 0.45, 3.88, 0.46, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -3.33095e-04, 1.19653e-05, 0.0),
    3: (0.0, -1.05386e-03, 3.9591e-06, -1.50081e-06),
    8: (0.0, 3.02633e-03, 2.68826e-04, 1.02771e-04),
    9: (0.0, 9.09002e-03, 6.83074e-04, 2.06543e-04),
    15: (0.0, -6.19167e-03, 1.33195e-04, -2.07936e-04),
    16: (0.0, 1e-03, -5.21145e-04, -4.85216e-05),
    17: (0.0, 7.04979e-03, -9.32933e-04, 1.7033e-05),
    18: (0.0, -2.52136e-05, -4.06686e-04, 0.0),
}  # fmt: skip


def rows(d7, d14, d16, d18):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (15.585, 0.7, (1.864, 40.58)),
        (4.443, 1.55, None),
        (0.0, 5.9, (1.883, 40.76)),
        (0.0, 0.1, None),  # 5
        (7.056, 0.77, (2.0027, 19.32)),
        (8.202, d7, None),
        (3.647, 1.27, (1.497, 81.54)),
        (13.889, 0.15, None),
        (0.0, 0.15, None),  # 10: stop
        (24.353, 2.0, (1.497, 81.54)),
        (-5.948, 0.1, None),
        (35.719, 2.0, (1.76182, 26.52)),
        (5.339, d14, None),
        (13.282, 2.0, (1.497, 81.54)),  # 15
        (-3.692, d16, None),
        (-3.474, 0.5, (1.6779, 55.34)),
        (34.692, d18, None),
        (0.0, 0.5, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
