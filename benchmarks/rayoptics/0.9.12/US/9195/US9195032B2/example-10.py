"""US9195032B2/example-10: zoom lens, 9 elements, 4.58 to 17.67 mm, f/2.06 to 4.92. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.58, 2.06, 42.465, 18.72, 3.82, 2.99, 1.79),
    2: (8.9, 3.26, None, 10.71, 2.61, 12.94, 1.06),
    3: (17.67, 4.92, None, 1.66, 4.6, 20.29, 0.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.02335e-05, -1.22144e-06, 1.56276e-08, -1.18185e-10),
    2: (-0.381, -1.7464e-04, -1.56968e-06, 1.98476e-08, -6.03739e-10),
    8: (-0.31, -6.99639e-05, 1.62806e-07, 1.23244e-08, 0.0),
    9: (0.0, 1.31566e-04, -1.80279e-08, 1.3e-08, 0.0),
    16: (0.0, 2.46234e-04, -6.33452e-06, 3.86311e-07, 0.0),
    17: (0.0, 2.31935e-04, -4.77549e-06, -2.39171e-07, 2.15321e-09),
    18: (0.0, -6.23737e-04, 2.24258e-05, -1.07557e-06, 0.0),
    19: (0.0, 6.10677e-04, 2.86846e-05, -2.10458e-06, 2.60906e-08),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-28.431, 0.7, (1.74156, 49.21)),  # 1
        (7.498, 2.52, None),
        (0.0, 9.6, (1.834, 37.18)),
        (0.0, 0.2, None),
        (23.587, 1.4, (1.94595, 17.94)),  # 5
        (48.81, d6, None),
        (0.0, 0.44, None),  # 7: stop
        (7.803, 2.7, (1.58253, 59.32)),
        (-99.626, 0.2, None),
        (8.542, 1.38, (1.51633, 64.14)),  # 10
        (10.2, 0.5, (1.84666, 23.78)),
        (5.59, 0.88, None),
        (12.617, 0.5, (1.64769, 33.79)),
        (6.926, 1.9, (1.58313, 59.38)),
        (-33.63, d15, None),  # 15
        (34.163, 0.6, (1.58253, 59.32)),
        (7.376, d17, None),
        (27.5, 2.32, (1.53071, 55.69)),
        (-7.809, d19, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 20
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
