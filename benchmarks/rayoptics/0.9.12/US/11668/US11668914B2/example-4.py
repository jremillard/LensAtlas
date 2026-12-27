"""US11668914B2/example-4: zoom lens, 27 elements, 72.45 to 193.616 mm, f/2.9 to 2.93. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d35, d39, d41, d47
    1: (72.4498, 2.89921, 16.8894, 1.3025, 49.5216, 2.4, 23.4616, 4.7441, 1.097969),
    2: (119.9979, 2.9136, None, 28.0338, 22.7904, 4.7354, 20.56, 5.3101, 1.06782),
    3: (193.6156, 2.92705, None, 49.8241, 1.0, 2.6403, 24.6055, 3.3598, 1.129498),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (12.5623, -3.63281e-06, -8.21499e-09, 9.56442e-11, -2.82844e-13, 4.08799e-16, 9.50559e-19),
    31: (-1.8411, 2.47963e-06, -4.00963e-09, 6.19911e-11, -2.4294e-14, -5.02635e-16, 2.3278e-18),
}  # fmt: skip


def rows(d6, d16, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.1447, 2.4, (1.90366, 31.3)),  # 1
        (81.8226, 1.4, None),
        (81.6025, 9.5072, (1.437, 95.1)),
        (-3497.5179, 0.2, None),
        (99.5041, 10.5141, (1.437, 95.1)),  # 5
        (1686.5958, d6, None),
        (182.853, 6.0001, (1.7552, 27.5)),
        (-256.9853, 0.3211, None),
        (-574.8408, 1.5, (1.70154, 41.1)),
        (38.8656, 8.9655, None),  # 10
        (-284.4491, 1.5, (1.497, 81.6)),
        (41.2609, 0.01, (1.56732, 42.8)),
        (41.2609, 4.4601, (1.90366, 31.3)),
        (162.7497, 4.615, None),
        (-49.8284, 1.5, (1.62299, 58.1)),  # 15
        (-271.9175, d16, None),
        (79.61, 5.009, (1.834, 37.3)),
        (-155.9502, 1.0, None),
        (46.6213, 3.5, (1.497, 81.6)),
        (106.0095, 2.7, None),  # 20
        (0.0, 3.0, None),  # 21: stop
        (-545.7821, 6.6038, (1.437, 95.1)),
        (-44.2983, 0.01, (1.56732, 42.8)),
        (-44.2983, 1.2, (1.84666, 23.8)),
        (53.6389, 2.4, None),  # 25
        (40.4765, 1.5, (1.84666, 23.8)),
        (30.5811, 0.01, (1.56732, 42.8)),
        (30.5811, 6.0, (1.497, 81.6)),
        (247.4879, 0.3, None),
        (88.7559, 5.4, (1.58699, 59.5)),  # 30
        (-61.4897, 3.0, None),
        (-51.3979, 1.4, (1.58144, 40.9)),
        (-279.4913, 0.01, (1.56732, 42.8)),
        (-279.4913, 3.7, (1.84666, 23.8)),
        (-45.5505, d35, None),  # 35
        (-1582.9891, 3.3795, (1.86966, 20)),
        (-43.8412, 0.01, (1.56732, 42.8)),
        (-43.8412, 0.7, (1.70154, 41.1)),
        (38.7634, d39, None),
        (96.7947, 4.7348, (1.72825, 28.3)),  # 40
        (-87.1264, d41, None),
        (-48.6412, 1.4, (1.84666, 23.8)),
        (125.5501, 0.2, None),
        (43.2289, 4.3197, (1.65844, 50.9)),
        (114.1917, 31.0, None),  # 45
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d47, None),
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
