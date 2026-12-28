"""US8908284B2/embodiment-1: zoom lens, 13 elements, 18.58 to 53.36 mm, f/3.6 to 5.69. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13, d25, d29
    1: (18.58, 3.6, 36.33, 0.6, 12.88, 3.21, 2.48, 11.38, 0.495386),
    2: (27.82, 4.27, 26.15, 8.07, 7.33, 3.97, 1.71, 17.48, 0.496656),
    3: (53.36, 5.69, 14.36, 20.2, 0.54, 4.67, 1.02, 30.69, 0.490186),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (20.3284, 1.34534e-05, 9.74836e-08, -5.46269e-10, 7.4862e-12, 0.0),
    18: (-4.0286, -1.06804e-04, -4.99512e-06, -1.13675e-08, -3.18466e-09, 6.43346e-11),
    19: (0.0, 1.4082e-04, -3.17915e-06, -8.57069e-08, 1.14883e-09, -1.17453e-12),
    23: (-0.967257, -2.37994e-05, 1.12104e-07, 5.00265e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.669, 1.7, (1.84666, 23.9)),  # 1
        (35.524, 4.6, (1.6968, 55.5)),
        (204.82, d3, None),
        (34.378, 1.2, (1.83481, 42.7)),
        (10.658, 6.37, None),  # 5
        (-54.819, 1.0, (1.85135, 40.1)),
        (40.459, 0.15, None),
        (21.274, 2.6, (1.92286, 18.9)),
        (74.846, d9, None),
        (16.794, 1.4, (1.7725, 49.6)),  # 10
        (36.819, d11, None),
        (-16.363, 0.55, (1.883, 40.8)),
        (-55.623, d13, None),
        (14.081, 3.8, (1.6968, 55.5)),
        (-14.081, 0.8, (1.84666, 23.9)),  # 15
        (-24.638, 0.8, None),
        (0.0, 2.0, None),  # 17: stop
        (23.987, 2.0, (1.58313, 59.4)),
        (82.591, 2.8, None),
        (-42.91, 0.6, (1.90366, 31.3)),  # 20
        (26.991, 6.0, None),
        (25.069, 2.0, (1.52996, 55.8)),
        (25.588, 1.99, None),
        (-201.896, 2.0, (1.84666, 23.9)),
        (-43.203, d25, None),  # 25
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d29, None),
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
