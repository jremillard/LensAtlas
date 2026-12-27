"""US9602733B2/example-11: zoom lens, 8 elements, 14.35 to 40.95 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (14.35, 3.64, 41.78, 18.94, 3.05, 4.0),
    2: (24.24, 4.45, None, 6.38, 7.63, 5.51),
    3: (40.95, 5.82, None, 0.6, 11.46, 15.92),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.6459e-05, -9.65472e-08, -7.99425e-11),
    2: (0.0, -1.27577e-05, 2.22192e-07, -3.29968e-09),
    5: (0.0, 1.09704e-05, 6.44001e-07, 3.49708e-09),
    8: (0.0, -1.54512e-04, -1.80912e-06, -2.03039e-08),
    13: (0.0, 7.54296e-05, -9.52666e-07, 0.0),
    15: (0.0, 2.58189e-06, -3.97178e-08, 1.56159e-10),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-54.872, 0.8, (1.854, 40.39)),  # 1
        (14.575, 3.5, None),
        (28.865, 1.5, (1.94595, 17.98)),
        (88.726, d4, None),
        (10.928, 2.02, (1.76802, 49.24)),  # 5
        (28.839, 1.0, None),
        (0.0, 2.01, None),  # 7: stop
        (19.878, 2.01, (1.76802, 49.24)),
        (-166.884, 0.6, (1.8, 29.84)),
        (8.353, 3.01, (1.58913, 61.14)),  # 10
        (-59.731, d11, None),
        (-97.435, 0.4, (1.58313, 59.38)),
        (14.552, d13, None),
        (-1686.356, 3.3, (1.76802, 49.24)),
        (-25.233, 12.0, None),  # 15
        (0.0, 3.0, (1.51633, 64.14)),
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
