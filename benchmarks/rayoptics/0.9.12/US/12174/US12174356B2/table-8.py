"""US12174356B2/table-8: zoom lens, 6 elements, 24.5 to 35.5 mm, f/9.41 to 11. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13
    1: (24.5, 9.41, 26.84, 28.8, 1.5, 36.7),
    2: (26.73, 9.73, 27.07, 24.69, 1.52, 38.07),
    3: (35.5, 11.0, 21.05, 13.57, 1.59, 43.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.68514e-07, 3.76986e-08, -7.83455e-10, 4.73817e-12),
    13: (0.0, 1.28808e-04, -1.62031e-05, 3.98366e-06, -2.76591e-07),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.077, 1.0, (1.48749, 70.2)),  # 1
        (11.855, 6.1, None),
        (-46.388, 1.7, (1.5311, 55.9)),
        (66.382, 0.4, None),
        (18.651, 2.51, (1.51742, 52.4)),  # 5
        (49.111, d6, None),
        (0.0, 1.0, None),  # 7: stop
        (38.354, 1.54, (1.497, 81.5)),
        (-53.188, 1.47, None),
        (8.415, 1.67, (1.56732, 42.8)),  # 10
        (27.462, d11, None),
        (15.014, 0.6, (1.82115, 24.1)),
        (7.963, d13, None),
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
