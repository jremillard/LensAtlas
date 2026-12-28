"""US11789247B2/example-9: zoom lens, 10 elements, 6.76 to 24.77 mm, f/2.88 to 4.12. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18, d20
    1: (6.76, 2.88, 43.79, 22.2, 1.7, 3.51, 4.91, 1.13),
    2: (11.73, 3.5, 32.45, 10.36, 5.16, 5.77, 3.36, 2.68),
    3: (24.77, 4.12, 17.67, 2.0, 11.47, 12.26, 0.5, 5.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.82471e-05, -2.56926e-08, 7.70515e-10, -1.19234e-11, 4.41561e-14),
    2: (0.0, -2.87142e-05, 8.39916e-08, -1.68491e-08, 4.42451e-10, -4.88987e-12),
    7: (0.0, -5.2043e-05, -8.68508e-08, -1.21062e-10, -3.51842e-11, 0.0),
    8: (0.0, 6.36395e-05, -4.627e-08, -2.98057e-09, 2.12547e-11, 0.0),
    16: (0.0, 8.85292e-05, 1.0915e-06, -4.00734e-07, 3.66866e-08, -1.17006e-09),
}  # fmt: skip


def rows(d6, d14, d16, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.185, 1.2, (1.75501, 51.2)),  # 1
        (9.263, 6.91, None),
        (-17.67, 0.75, (1.497, 81.5)),
        (-1924.189, 0.1, None),
        (33.538, 1.54, (1.92286, 18.9)),  # 5
        (168.462, d6, None),
        (10.994, 3.17, (1.6935, 53.2)),
        (-237.615, 1.02, None),
        (0.0, 1.56, None),  # 9: stop
        (31.539, 0.55, (1.95375, 32.3)),  # 10
        (7.623, 4.03, (1.497, 81.5)),
        (-82.016, 0.1, None),
        (24.898, 2.2, (1.497, 81.5)),
        (-24.594, d14, None),
        (92.58, 0.5, (1.61881, 63.9)),  # 15
        (11.725, d16, None),
        (36.695, 3.13, (1.6968, 55.5)),
        (-22.404, d18, None),
        (-62.805, 0.8, (1.755, 52.3)),
        (64.121, d20, None),  # 20
        (0.0, 0.59, (1.51633, 64.1)),
        (0.0, 0.71, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 1.2, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
