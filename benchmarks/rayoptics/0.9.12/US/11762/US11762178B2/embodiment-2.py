"""US11762178B2/embodiment-2: zoom lens, 7 elements, 28.02 to 12.25 mm, f/3.81 to 2.77. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11
    1: (28.02, 3.81, 5.55, 0.03, 5.77, 5.76),
    2: (16.37, 3.34, 9.55, 6.88, 3.7, 0.98),
    3: (12.25, 2.77, 12.85, 10.75, 0.54, 0.27),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -2.39e-03, 6.8623e-05, -1.3503e-06, 6.436e-09, -2.75e-10, 5.5339e-12, -3.1488e-13),
    8: (0.0, -1.92e-03, 9.1762e-05, -3.0886e-07, -9.8462e-09, 5.5977e-10, -9.2928e-12, 5.1821e-13),
}  # fmt: skip


def rows(d4, d8, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-57.9533, 10.0, (1.52, 64.2)),  # 1
        (-154.246, 0.6, None),
        (-14.1402, 1.0, (1.63, 62.4)),
        (71.9797, d4, None),
        (7.3617, 4.22, (1.76, 50.1)),  # 5: stop
        (-49.717, 0.5405, None),
        (16.4368, 0.8408, (1.67, 20.4)),
        (5.988, d8, None),
        (15.167, 1.8982, (1.69, 42)),
        (-7.6371, 0.6, (1.57, 69.1)),  # 10
        (6320.196, d11, None),
        (-19.9598, 1.3, (1.92, 21.5)),
        (-1433.7, 11.9393, None),
        (0.0, 0.21, (1.52, 64.2)),
        (0.0, 0.29, None),  # 15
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
