"""US7974017B2/example-2: zoom lens, 7 elements, 4.53 to 21.74 mm, f/2.88 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.53, 2.88, 45.62, 19.84, 0.23, 1.6, 2.51),
    2: (11.6, 4.64, None, 5.45, 6.88, 2.5, 2.16),
    3: (21.74, 6.0, None, 1.5, 13.04, 6.0, 1.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.47752e-04, -8.91704e-06, 5.85976e-08, 0.0),
    2: (0.0, 1.30254e-04, -1.83562e-06, -3.59895e-07, 3.46324e-09),
    6: (0.0, -8.80733e-04, -2.63541e-05, -2.19176e-06, 0.0),
    7: (0.0, 3.66913e-06, -3.40917e-05, -1.13661e-06, 0.0),
    13: (0.0, 1.98305e-04, -1.3164e-05, 0.0, 0.0),
    14: (0.0, 4.71006e-04, 0.0, 0.0, 0.0),
    15: (0.0, 9.51166e-04, 8.56015e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-27.016, 0.7, (1.85135, 40.1)),  # 1
        (7.61, 1.7, None),
        (13.311, 2.2, (1.92286, 20.88)),
        (93.847, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (6.462, 2.5, (1.497, 81.54)),
        (-11.052, 0.0, None),
        (7.271, 2.2, (1.883, 40.76)),
        (-9.443, 0.5, (1.90366, 31.32)),
        (3.961, 1.65, None),  # 10
        (0.0, d11, None),
        (-22.783, 1.1, (1.497, 81.54)),
        (-60.731, d13, None),
        (34.126, 2.0, (1.77377, 47.17)),
        (-12.529, d15, None),  # 15
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.5, None),
        (0.0, 0.49, (1.51633, 64.14)),
        (0.0, 0.36, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
