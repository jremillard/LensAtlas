"""US11194138B2/example-1: zoom lens, 20 elements, 10.77 to 20.39 mm, f/2.59 to 2.83. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d14, d34
    1: (10.77, 2.59, 87.7, 55.3, 41.59),
    2: (20.39, 2.83, 42.56, 4.73, 67.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 7.78151e-07, 2.96474e-09, -9.89601e-12, 1.96147e-14, -1.33549e-17),
    23: (0.0, 2.04982e-06, -1.1314e-09, 4.59318e-12, -2.39441e-14, 3.5754e-17),
}  # fmt: skip


def rows(d14, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (108.662, 3.5, (1.91082, 35.3)),  # 1
        (32.5, 23.66, None),
        (398.271, 2.1, (1.59282, 68.6)),
        (64.454, 10.72, None),
        (-84.065, 2.0, (1.59522, 67.7)),  # 5
        (41.252, 15.88, (1.762, 40.1)),
        (-66.249, 3.08, None),
        (-48.343, 2.2, (1.59522, 67.7)),
        (46.899, 2.64, None),
        (67.951, 9.4, (1.57501, 41.5)),  # 10
        (-124.361, 5.19, None),
        (-68.304, 1.8, (1.59522, 67.7)),
        (133.428, 4.36, (1.762, 40.1)),
        (-385.931, d14, None),
        (0.0, 2.0, None),  # 15: stop
        (493.304, 5.45, (1.95375, 32.3)),
        (-46.058, 1.4, (1.92286, 18.9)),
        (-656.581, 5.44, None),
        (-629.12, 1.75, (1.95375, 32.3)),
        (30.714, 6.2, (1.85896, 22.7)),  # 20
        (-313.967, 1.55, None),
        (32.711, 7.96, (1.456, 90.3)),
        (-101.745, 12.1, None),
        (-46.6, 1.4, (1.7725, 49.6)),
        (68.661, 10.35, (1.43875, 94.7)),  # 25
        (-32.683, 0.8, None),
        (67.058, 12.37, (1.43875, 94.7)),
        (-25.793, 1.8, (1.72916, 54.7)),
        (-65.607, 3.0, None),
        (-110.632, 1.9, (1.7725, 49.6)),  # 30
        (110.632, 7.43, (1.43875, 94.7)),
        (-59.558, 1.0, None),
        (84.489, 4.37, (1.59349, 67)),
        (-2825.008, d34, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
