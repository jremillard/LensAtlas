"""US11635602B2/table-2: zoom lens, 16 elements, 16.48 to 33.95 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d15, d20, d29
    1: (16.48, 4.12, 52.7, 19.85, 1.18, 11.17, 10.35),
    2: (24.0, 4.12, 42.03, 8.58, 5.79, 5.4, 19.54),
    3: (33.95, 4.12, 32.51, 2.01, 8.47, 1.0, 33.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.32359e-05, 1.46316e-07, -5.6469e-10, 1.09573e-12, -1.05221e-15, 4.0955e-19),
    2: (-1.0, -1.12664e-05, 1.61657e-07, -4.35914e-10, 1.02218e-11, -8.87102e-14, 1.76028e-16),
    3: (0.0, -1.52871e-06, -5.40224e-08, 5.97801e-10, -2.50712e-12, 4.0354e-15, 0.0),
    4: (0.0, 8.88405e-06, -2.60726e-08, 1.08975e-10, 1.68919e-12, -6.74769e-16, 0.0),
    26: (0.0, -1.62439e-04, 6.0722e-07, -6.82615e-10, -1.08552e-12, 0.0, 0.0),
    27: (0.0, -1.35328e-04, 7.80822e-07, -1.79569e-09, 1.61333e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d15, d20, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.36, 2.7, (1.58313, 59.4)),  # 1
        (12.588, 9.1, None),
        (900.0, 1.9, (1.854, 40.4)),
        (353.481, 4.5, None),
        (-32.58, 1.6, (1.53775, 74.7)),  # 5
        (23.969, 1.0, None),
        (26.882, 5.5, (1.72047, 34.7)),
        (-298.569, d8, None),
        (27.007, 0.9, (2.0509, 26.9)),
        (18.371, 4.9, (1.57501, 41.5)),  # 10
        (-120.739, 6.94, None),
        (0.0, 1.0, None),  # 12: stop
        (22.071, 1.0, (2.00069, 25.5)),
        (15.606, 6.1, (1.497, 81.5)),
        (-102.827, d15, None),  # 15
        (-74.871, 0.9, (2.0509, 26.9)),
        (100.908, 0.5, None),
        (51.736, 4.8, (1.84666, 23.8)),
        (-18.675, 0.9, (1.8061, 33.3)),
        (66.396, d20, None),  # 20
        (24.874, 8.4, (1.497, 81.5)),
        (-39.695, 0.15, None),
        (44.117, 8.4, (1.497, 81.5)),
        (-21.046, 1.2, (1.883, 40.8)),
        (169.449, 2.35, None),  # 25
        (438.588, 1.8, (1.854, 40.4)),
        (50.582, 9.1, None),
        (-540.845, 3.9, (1.60342, 38)),
        (-60.381, d29, None),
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
