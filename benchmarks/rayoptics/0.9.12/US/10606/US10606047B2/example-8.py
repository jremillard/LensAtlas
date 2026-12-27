"""US10606047B2/example-8: zoom lens, 18 elements, 16.4 to 34 mm, f/2.82 to 2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d24, d32
    1: (16.4, 2.82, 53.7, 24.76, 3.0, 10.436, 39.319),
    2: (24.5, 2.94, None, 10.384, 13.194, 5.904, 46.677),
    3: (34.0, 2.87, None, 2.515, 18.503, 1.2, 60.163),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.40178e-06, -8.95764e-13, -3.96805e-12, 4.6792e-15),
    2: (-1.0, 7.02698e-06, 3.10152e-09, 4.96276e-11, -1.3672e-13),
    3: (0.0, -4.7976e-06, 4.18425e-09, -2.12106e-11, -4.47103e-14),
    24: (0.0, -2.30912e-06, 3.28341e-10, 7.64754e-12, -1.27403e-14),
    32: (0.0, 8.57278e-06, 4.99626e-09, 2.15301e-12, 9.13336e-15),
}  # fmt: skip


def rows(d8, d16, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (118.11493, 3.0, (1.7669, 46.9)),  # 1
        (18.50197, 15.261, None),
        (-116.4755, 1.7, (1.7669, 46.9)),
        (99.79733, 2.879, None),
        (-111.98406, 1.7, (1.497, 81.7)),  # 5
        (50.34852, 1.2, None),
        (48.79982, 5.385, (1.7552, 27.6)),
        (-178.95096, d8, None),
        (65.28171, 4.673, (1.64769, 33.7)),
        (-174.54058, 0.1, None),  # 10
        (48.60726, 1.0, (1.84666, 23.8)),
        (21.59175, 4.835, (1.60342, 38)),
        (70.71902, 5.472, None),
        (52.04753, 6.934, (1.497, 81.7)),
        (-32.71006, 1.4, (1.84666, 23.8)),  # 15
        (-47.15395, d16, None),
        (0.0, 3.263, None),  # 17: stop
        (-39.13637, 1.3, (1.90366, 31.3)),
        (45.27882, 0.1, None),
        (44.76406, 4.806, (1.84666, 23.8)),  # 20
        (-47.87829, 2.0, None),
        (-52.7676, 1.3, (1.804, 46.6)),
        (37.74504, 3.318, (1.80518, 25.4)),
        (146.86303, d24, None),
        (37.72449, 7.793, (1.497, 81.7)),  # 25
        (-39.14542, 0.1, None),
        (98.93544, 7.448, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (206.14892, 0.5, None),
        (59.16975, 6.27, (1.497, 81.7)),  # 30
        (-61.60359, 2.0, (1.8061, 41)),
        (-100.28613, d32, None),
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
