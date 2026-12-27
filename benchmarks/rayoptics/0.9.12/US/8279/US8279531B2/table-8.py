"""US8279531B2/table-8: zoom lens, 9 elements, 4.35 to 17.617 mm, f/3.42 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d15, d17, d21
    1: (4.35, 3.42015, 42.9474, 17.7546, 3.8, 2.6, 0.396382),
    2: (7.4474, 4.79568, None, 11.1758, 3.7257, 9.2531, 0.340865),
    3: (17.6174, 6.09994, None, 0.9, 8.9165, 14.3381, 0.399014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.01792e-04, -4.37333e-06, 1.6638e-08, -5.75782e-10),
    9: (-0.549906, 1.2419e-04, 1.47047e-06, -9.51055e-09, 6.33967e-09),
    14: (0.0, -8.48846e-04, -2.27336e-06, -5.96615e-07, 0.0),
    16: (0.0, -1.72324e-04, -2.8827e-05, 1.58378e-06, 0.0),
    18: (0.0, -4.38292e-05, 1.49332e-05, 1.80473e-07, 0.0),
    19: (0.0, 1.67595e-04, 2.25549e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1001.7976, 0.7, (1.8047, 41)),  # 1
        (9.2529, 2.32, None),
        (0.0, 8.76, (1.84666, 23.8)),
        (0.0, 2.7179, None),
        (-6.0897, 0.4, (1.72916, 54.7)),  # 5
        (-18.9012, 1.4001, (1.84666, 23.8)),
        (-9.0779, d7, None),
        (0.0, -0.2, None),  # 8: stop
        (6.773, 3.1812, (1.51443, 63.3)),
        (-39.1762, 0.7489, None),  # 10
        (25.3154, 2.2768, (1.497, 81.6)),
        (-7.1445, 0.4, (1.8061, 33.3)),
        (24.666, 0.3659, None),
        (25.8972, 2.1602, (1.51443, 63.3)),
        (-10.2908, d15, None),  # 15
        (-21.978, 0.7, (1.60602, 57.4)),
        (11.5935, d17, None),
        (26.5807, 2.5144, (1.60602, 57.4)),
        (-12.5178, 3.0, None),
        (0.0, 0.9, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
