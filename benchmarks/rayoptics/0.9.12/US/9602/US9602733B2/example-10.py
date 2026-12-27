"""US9602733B2/example-10: zoom lens, 7 elements, 14.35 to 40.95 mm, f/3.64 to 5.82. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (14.35, 3.64, 41.63, 19.73, 3.01, 3.97),
    2: (24.24, 4.45, None, 7.05, 8.53, 5.51),
    3: (40.95, 5.82, None, 0.6, 13.8, 14.31),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.72241e-05, -5.99429e-08, 1.91612e-11),
    2: (0.0, 2.14057e-06, 1.97234e-07, -1.42016e-09),
    5: (0.0, 4.22435e-05, 5.32305e-08, 6.25519e-08),
    8: (0.0, -2.99726e-04, -2.22853e-06, -2.47487e-07),
    12: (0.0, 8.99368e-05, -6.95079e-07, 0.0),
    14: (0.0, -1.81614e-07, -3.28774e-08, 1.79232e-10),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-168.268, 0.8, (1.854, 40.39)),  # 1
        (15.084, 3.5, None),
        (21.978, 1.5, (1.94595, 17.98)),
        (37.039, d4, None),
        (8.851, 2.27, (1.76802, 49.24)),  # 5
        (16.925, 2.0, None),
        (0.0, 1.06, None),  # 7: stop
        (25.356, 3.0, (1.7432, 49.34)),
        (-7.627, 0.6, (1.8, 29.84)),
        (89.056, d10, None),  # 10
        (199.095, 0.4, (1.58313, 59.38)),
        (18.947, d12, None),
        (-115.357, 3.3, (1.76802, 49.24)),
        (-22.102, 12.0, None),
        (0.0, 3.0, (1.51633, 64.14)),  # 15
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
