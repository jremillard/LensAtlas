"""US9715092B2/embodiment-10: zoom lens, 11 elements, 1.71 to 8.56 mm, f/1.6 to 3.5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d19, d21
    1: (1.71, 1.6, None, 33.11, 1.67, 3.39),
    2: (2.77, 1.89, None, 17.98, 1.59, 5.62),
    3: (8.56, 3.5, 26.73, 1.47, 1.63, 17.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.0883459, -1.14811e-04, 5.57176e-07, 2.19466e-09, 0.0, 0.0),
    11: (2.36941, 6.74315e-05, 1.67148e-06, -1.66281e-09, 0.0, 0.0),
    20: (0.0, -1.30255e-03, -1.07107e-06, -1.06843e-06, 1.84286e-08, 2.99759e-09),
    21: (0.0, -1.0911e-03, 5.67614e-06, -1.31367e-06, 5.79101e-08, 2.23959e-09),
}  # fmt: skip


def rows(d8, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.691, 1.3, (1.804, 46.6)),  # 1
        (10.001, 4.91, None),
        (44.432, 0.8, (1.788, 47.4)),
        (7.981, 3.64, None),
        (-432.818, 0.5, (1.755, 52.3)),  # 5
        (14.102, 1.26, None),
        (14.377, 2.36, (1.95906, 17.5)),
        (38.724, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (9.716, 2.98, (1.55332, 71.7)),  # 10
        (-33.063, 2.59, None),
        (34.349, 1.53, (1.497, 81.5)),
        (-16.775, 0.4, (1.883, 40.8)),
        (42.341, 0.13, None),
        (11.276, 1.61, (1.497, 81.5)),  # 15
        (-30.055, 0.4, (1.91082, 35.3)),
        (11.924, 0.25, None),
        (12.868, 1.89, (1.6968, 55.5)),
        (-12.785, d19, None),
        (42.92, 0.8, (1.85135, 40.1)),  # 20
        (35.08, d21, None),
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, 1.5, None),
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
