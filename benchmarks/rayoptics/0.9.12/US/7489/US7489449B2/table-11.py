"""US7489449B2/table-11: zoom lens, 11 elements, 16.74 to 26.7 mm, f/2.2 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d11, d13, d21, d23
    1: (16.74, 2.2, 20.07, 19.91, 1.02, 34.8, 0.531026),
    2: (21.15, 2.4, 10.82, 19.49, 2.78, 39.8, 0.434454),
    3: (26.7, 2.64, 4.7, 16.48, 5.01, 45.31, 0.301638),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    14: (-1.0, -7.5609207e-05, -7.4010104e-05, -1.7573032e-06, 1.2508684e-07, 1.3596765e-08, 3.5007261e-10, -5.3632157e-11, -9.3218004e-12, -8.4612049e-13, -3.8671459e-14, 3.4331259e-15, 1.2870618e-15, 2.4291147e-16, -2.4917516e-17),
    15: (-1.0, -8.8458449e-05, -3.6003689e-05, -1.14971e-06, 3.9525513e-08, 9.2122059e-09, 7.9745206e-10, 9.7049638e-12, 2.4198405e-12, -2.1165429e-12, 3.4360563e-14, 1.0178094e-14, -9.701264e-16, -8.2429488e-16, 9.8304623e-17),
}  # fmt: skip


def rows(d9, d11, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (58.441, 5.69, (1.5168, 64.2)),  # 1: stop
        (302.267, 0.5, None),
        (42.267, 1.8, (1.7725, 49.6)),
        (20.479, 5.18, None),
        (71.66, 1.6, (1.7725, 49.6)),  # 5
        (22.791, 4.08, None),
        (306.191, 3.2, (1.84666, 23.8)),
        (-86.088, 1.5, (1.60311, 60.7)),
        (38.378, d9, None),
        (38.287, 4.39, (1.60342, 38)),  # 10
        (-198.301, d11, None),
        (24.943, 4.93, (1.56384, 60.8)),
        (-59.692, d13, None),
        (68.066, 1.2, (1.68893, 31.1)),
        (21.35, 3.54, None),  # 15
        (-22.796, 1.2, (1.84666, 23.8)),
        (64.532, 0.2, None),
        (89.912, 4.92, (1.6779, 55.3)),
        (-26.721, 0.2, None),
        (170.625, 4.75, (1.6727, 32.2)),  # 20
        (-25.381, d21, None),
        (0.0, 1.05, (1.50847, 61.2)),
        (0.0, d23, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
