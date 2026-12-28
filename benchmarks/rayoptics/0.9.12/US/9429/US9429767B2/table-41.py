"""US9429767B2/table-41: zoom lens, 10 elements, 4.11 to 19.37 mm, f/2.48 to 6.03. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d26
    1: (4.11, 2.48, 37.17, 13.5, 2.067, 1.559, 0.368229),
    2: (8.96, 4.06, 19.21, 6.823, 1.768, 8.535, 0.36565),
    3: (19.37, 6.03, 8.78, 0.5, 8.758, 7.868, 0.371854),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -7.61269e-04, 3.89686e-05, -5.50013e-07),
    2: (-0.8638, -5.45865e-04, 4.18523e-05, 6.25047e-07),
    7: (0.0, 8.93254e-04, -1.03024e-05, 0.0),
    8: (0.0, 5.28302e-04, -2.27196e-05, 0.0),
    10: (-1.1952, 3.85536e-04, 6.58467e-06, 2.33672e-07),
    11: (0.0, 7.04323e-04, -3.18758e-06, 0.0),
    19: (0.0, -1.62345e-03, 6.39719e-05, 0.0),
    20: (0.0, -1.1442e-03, 7.65647e-05, 0.0),
    21: (0.0, 7.65337e-04, -1.84305e-04, -7.37579e-06),
    22: (0.0, 2.82047e-03, -3.20098e-04, 1.46908e-06),
}  # fmt: skip


def rows(d8, d16, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.816, 0.4, (1.7725, 49.5)),  # 1
        (6.329, 1.4, None),
        (0.0, 4.0, (1.91082, 35.3)),
        (0.0, 0.489, None),
        (-9.525, 1.006, (1.94594, 18)),  # 5
        (-6.754, 0.292, None),
        (-5.263, 0.6, (1.7725, 49.5)),
        (-10.151, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.454, 1.929, (1.61881, 63.9)),  # 10
        (-13.804, 0.442, None),
        (19.601, 1.399, (1.497, 81.6)),
        (-15.449, 0.818, (1.91082, 35.3)),
        (4.652, 0.385, None),
        (5.91, 1.548, (1.59349, 67)),  # 15
        (-10.691, d16, None),
        (-16.746, 0.877, (1.78472, 25.7)),
        (-6.667, 0.414, None),
        (-7.634, 0.5, (1.8208, 42.7)),
        (17.66, d20, None),  # 20
        (-22.875, 1.395, (1.54358, 55.7)),
        (-7.437, 0.2, None),
        (0.0, 4.0, (1.91082, 35.3)),
        (0.0, 0.2, None),
        (0.0, 0.21, (1.5168, 64.2)),  # 25
        (0.0, d26, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
