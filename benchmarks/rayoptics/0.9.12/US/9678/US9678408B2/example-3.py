"""US9678408B2/example-3: zoom lens, 11 elements, 15.62 to 42.97 mm, f/2.5 to 3.15. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d7, d12, d15, d18, d20
    1: (15.62, 2.5, 35.65, 23.87, 5.69, 7.91, 0.77, 13.12, 3.0),
    2: (28.71, 2.88, 24.78, 0.9, 5.98, 6.38, 2.32, 5.1, 19.72),
    3: (42.97, 3.15, 17.63, 0.83, 0.09, 3.87, 4.69, 16.31, 16.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.98556e-06, -1.67674e-08, 2.77032e-10, -5.91334e-13),
    3: (0.0, 7.53013e-07, -1.77568e-08, -2.20841e-10, -2.23602e-13),
    8: (0.0, -9.98361e-06, -3.47467e-08, 2.21342e-10, -1.24169e-12),
    18: (0.0, 5.35227e-05, 9.26754e-08, -1.21473e-09, 0.0),
}  # fmt: skip


def rows(d6, d7, d12, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.173, 1.73, (1.71166, 48.2)),  # 1
        (16.453, 4.76, None),
        (-90.329, 0.99, (1.85135, 40.1)),
        (57.235, 0.38, None),
        (35.708, 1.69, (1.94595, 18)),  # 5
        (113.336, d6, None),
        (0.0, d7, None),  # 7: stop
        (21.957, 3.01, (1.83614, 42.5)),
        (-231.87, 1.32, None),
        (19.661, 3.48, (1.83586, 42.7)),  # 10
        (-86.236, 1.4, (1.85478, 24.8)),
        (12.5, d12, None),
        (16.786, 0.68, (1.83781, 39.2)),
        (9.994, 5.45, (1.73277, 53.8)),
        (-33.504, d15, None),  # 15
        (-32.117, 2.03, (1.84653, 23.8)),
        (-13.459, 0.58, (1.83629, 40.8)),
        (26.978, d18, None),
        (49.908, 3.15, (1.497, 81.5)),
        (-60.395, d20, None),  # 20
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
