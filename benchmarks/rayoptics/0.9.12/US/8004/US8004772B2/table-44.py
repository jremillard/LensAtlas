"""US8004772B2/table-44: zoom lens, 7 elements, 4.944 to 24.589 mm, f/2.87 to 6.03. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d17
    1: (4.944, 2.86849, 40.5984, 15.4234, 2.636, 3.3894, 0.429109),
    2: (10.9999, 4.47181, None, 4.4723, 7.7519, 4.023, 0.352292),
    3: (24.5887, 6.02934, None, 0.2, 21.3068, 2.6861, 0.387003),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.40725, 8.24033e-04, 7.65767e-06, -3.31358e-06, 2.82628e-07, -9.81656e-09, 1.18891e-10),
    3: (0.0, 1.68357e-04, 3.35244e-06, -2.18545e-06, 1.71187e-07, -5.50659e-09, 6.20096e-11),
    5: (0.0, -9.09029e-04, -1.11663e-05, -3.76602e-07, -1.69774e-07, 3.26901e-08, -1.59319e-09),
    12: (0.0, 4.98372e-05, 2.36765e-05, -1.16504e-06, 1.33583e-07, -4.0736e-09, 0.0),
    13: (0.0, 5.23496e-04, -1.1894e-05, 1.57366e-06, 3.0591e-08, -2.5168e-09, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (67.11508, 1.06, (1.8528, 39)),  # 1
        (5.93643, 1.504, None),
        (8.67244, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (6.04644, 1.5007, (1.68863, 52.8)),  # 5
        (-31.45638, 0.1, None),
        (8.02778, 1.526, (1.83481, 42.7)),
        (-7.47219, 0.01, (1.56732, 42.8)),
        (-7.47219, 0.4, (1.71736, 29.5)),
        (3.50287, 0.985, None),  # 10
        (0.0, d11, None),  # 11: stop
        (-107.3142, 1.334, (1.68863, 52.8)),
        (-12.02005, d13, None),
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d17, None),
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
