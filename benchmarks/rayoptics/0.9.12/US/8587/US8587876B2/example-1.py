"""US8587876B2/example-1: zoom lens, 7 elements, 5.1 to 19.16 mm, f/3.51 to 6.96. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (5.1, 3.51, 39.375, 11.09, 1.22, 3.49),
    2: (8.91, 5.45, None, 6.77, 11.03, 1.85),
    3: (19.16, 6.96, None, 0.4, 24.87, 0.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.08019e-03, -3.26772e-05, 3.75554e-07),
    2: (3.328, 6.5891e-04, 1.8888e-05, -7.45717e-07),
    5: (0.0, -6.95567e-04, 3.7413e-05, 1.19289e-07),
    6: (0.0, -5.64334e-04, 2.76133e-05, 3.58379e-07),
    8: (0.0, -3.97291e-04, 9.65125e-07, 0.0),
    9: (0.0, 4.5818e-04, 0.0, 0.0),
    14: (0.0, 4.52981e-04, 2.255e-09, 0.0),
    15: (0.0, -9.1914e-04, 1.88942e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-7.487, 0.97, (1.5311, 55.91)),  # 1
        (12.191, 1.79, None),
        (0.0, 7.0, (1.883, 40.8)),
        (0.0, 0.3, None),
        (30.132, 1.5, (1.63493, 23.9)),  # 5
        (-70.0, d6, None),
        (0.0, 0.7, None),  # 7: stop
        (6.129, 2.38, (1.497, 81.54)),
        (-16.278, 0.11, None),
        (11.001, 3.49, (1.76182, 26.52)),  # 10
        (-12.852, 0.4, (1.84666, 23.78)),
        (4.54, d12, None),
        (14.287, 2.9, (1.5311, 55.91)),
        (-9.746, d14, None),
        (-20.0, 0.61, (1.5311, 55.91)),  # 15
        (-20.0, 0.35, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
