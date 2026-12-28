"""US8988782B2/example-2: zoom lens, 8 elements, 3.69 to 18.4 mm, f/2.88 to 6.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.83, 17.04, 1.13, 1.91, 3.49),
    2: (10.9, 4.47, 19.57, 3.27, 7.25, 4.06, 3.71),
    3: (18.4, 6.06, 11.89, 1.0, 9.35, 11.07, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (724930.0, -1.88665e-04, 2.73911e-06, -2.5309e-08, 9.06436e-11),
    2: (-1.6752, 8.08558e-04, -1.57124e-05, 3.07847e-07, -3.32322e-09),
    6: (-0.174492, -2.32209e-04, -8.18348e-06, 2.12952e-06, -2.04114e-07),
    7: (10841.0, 5.10371e-04, -1.13661e-05, 3.35957e-06, -3.27356e-07),
    12: (0.00251329, -1.62065e-04, 1.08181e-05, -6.6936e-06, 6.63731e-07),
    15: (0.65568, -1.5242e-04, 1.25338e-05, -1.70536e-06, 8.11329e-08),
    17: (0.938925, 4.12324e-04, -1.82379e-05, 6.72135e-07, -9.42781e-09),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7807.084, 0.7, (1.85135, 40.1)),  # 1
        (4.673, 2.37, None),
        (10.081, 1.72, (2.00272, 19.3)),
        (21.746, d4, None),
        (0.0, -0.3, None),  # 5
        (6.04, 1.37, (1.83441, 37.3)),
        (-392.818, 0.2, None),
        (8.66, 1.1, (1.497, 81.5)),
        (28.543, 0.4, (1.92286, 20.9)),
        (4.683, 1.15, None),  # 10
        (-39.858, 0.94, (1.58313, 59.4)),
        (-6.785, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (19.51, 0.7, (1.55332, 71.7)),
        (10.124, d15, None),  # 15
        (25.156, 1.58, (1.58313, 59.4)),
        (-17.162, d17, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.37, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
