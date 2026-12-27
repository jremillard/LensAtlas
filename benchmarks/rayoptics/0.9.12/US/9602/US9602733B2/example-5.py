"""US9602733B2/example-5: zoom lens, 10 elements, 14.35 to 40.95 mm, f/3.54 to 5.64. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.35, 3.54, 41.655, 16.45, 3.02, 4.0),
    2: (24.24, 4.29, None, 5.83, 7.45, 5.5),
    3: (40.95, 5.64, None, 0.6, 11.34, 13.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.58338e-05, 7.43926e-07, -3.17228e-09),
    2: (0.0, -9.02659e-06, 7.91562e-07, 6.63653e-09),
    7: (0.0, -2.16487e-05, -2.76441e-07, 3.52567e-09),
    13: (0.0, 1.63113e-04, 1.77285e-06, 1.79008e-08),
    17: (0.0, 1.47209e-04, -2.16619e-06, 0.0),
    19: (0.0, -7.08922e-07, -2.93531e-08, 1.09182e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.128, 0.8, (1.854, 40.39)),  # 1
        (12.616, 3.5, None),
        (-48.386, 0.5, (1.618, 63.33)),
        (35.568, 0.2, None),
        (17.045, 1.5, (1.94595, 17.98)),  # 5
        (28.487, d6, None),
        (10.831, 2.21, (1.76802, 49.24)),
        (125.656, 0.6, (1.5927, 35.31)),
        (15.477, 2.0, None),
        (0.0, 1.0, None),  # 10: stop
        (12.815, 0.4, (1.80518, 25.42)),
        (8.0, 3.51, (1.497, 81.54)),
        (93.885, 0.2, None),
        (17.429, 1.2, (1.58313, 59.38)),
        (108.788, d15, None),  # 15
        (141.313, 0.4, (1.48749, 70.23)),
        (11.62, d17, None),
        (-23.253, 3.3, (1.76802, 49.24)),
        (-15.496, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),  # 20
        (0.0, 0.65, None),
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
