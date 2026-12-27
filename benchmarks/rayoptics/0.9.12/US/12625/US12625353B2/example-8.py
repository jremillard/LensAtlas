"""US12625353B2/example-8: zoom lens, 12 elements, 20.6 to 39 mm, f/4.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d17, d21
    1: (20.6, 4.1, 46.54, 18.34, 1.5, 2.88),
    2: (28.46, 4.1, None, 9.92, 0.59, 12.21),
    3: (39.0, 4.1, None, 1.5, 1.68, 19.54),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 4.03365e-05, 2.61305e-07, 4.93537e-09),
    17: (0.0, 1.07782e-04, 1.53281e-07, 1.05584e-08),
    20: (0.0, -8.22161e-05, -2.0623e-07, -1.64392e-09),
    21: (0.0, -8.59697e-05, -2.0179e-08, -5.63818e-10),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.207, 1.5, (1.56873, 63.1)),  # 1
        (16.622, 7.57, None),
        (-68.318, 1.05, (1.59282, 68.6)),
        (20.188, 1.88, None),
        (22.177, 4.81, (1.673, 38.1)),  # 5
        (303.175, d6, None),
        (-390.013, 3.82, (1.83481, 42.7)),
        (-22.157, 1.13, (1.85478, 24.8)),
        (-43.655, 2.83, None),
        (0.0, 2.0, None),  # 10: stop
        (17.738, 5.0, (1.62012, 49.5)),
        (-24.982, 1.04, (1.72916, 54.7)),
        (-126.82, 0.62, None),
        (-36.879, 1.3, (1.63636, 35.4)),
        (22.093, 2.12, None),  # 15
        (20.258, 8.0, (1.497, 81.5)),
        (-23.259, d17, None),
        (23.181, 0.8, (1.834, 37.2)),
        (16.379, 8.72, None),
        (-38.27, 2.0, (1.5311, 55.9)),  # 20
        (-1000.082, d21, None),
        (-94.189, 3.24, (1.90043, 37.4)),
        (-44.336, 12.68, None),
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
