"""US8154806B2/embodiment-3: zoom lens, 18 elements, 17.5 to 48 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d22, d32
    1: (17.5, 2.88, 2.76, 13.11, 6.39, 38.699771),
    2: (29.5, 2.88, 10.49, 4.54, 2.84, 52.782246),
    3: (48.0, 2.88, 23.12, 0.81, 1.22, 61.919018),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.10395, 4.12044e-07, -3.56056e-10, 1.84091e-13, 1.11807e-16),
    6: (-30.4232, 3.47459e-05, -1.09054e-07, 3.15972e-10, -3.5783e-13),
    25: (-5.48186, 3.27761e-05, -9.01837e-10, -2.25561e-10, 6.4219e-13),
}  # fmt: skip


def rows(d5, d15, d22, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (167.626, 0.1, (1.6977, 20.1)),  # 1
        (98.401, 4.0, (1.755, 71.5)),
        (1062.815, 0.2, None),
        (48.518, 5.5, (1.755, 71.5)),
        (99.861, d5, None),  # 5
        (155.814, 0.2, (1.52421, 51.4)),
        (80.988, 1.2, (1.7859, 44.2)),
        (12.294, 5.8, None),
        (-29.561, 1.0, (1.804, 46.6)),
        (49.465, 0.5, None),  # 10
        (33.375, 4.1, (1.7552, 27.5)),
        (-33.9, 1.4, None),
        (-18.309, 1.0, (1.83481, 42.7)),
        (608.453, 3.0, (1.7552, 27.5)),
        (-37.722, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (34.558, 5.0, (1.52249, 59.8)),
        (-31.388, 0.2, None),
        (28.621, 3.6, (1.48749, 70.2)),
        (114.17, 2.8, None),  # 20
        (-26.157, 1.0, (1.834, 37.2)),
        (-202.899, d22, None),
        (154.631, 3.2, (1.48749, 70.2)),
        (-79.415, 0.3, (1.52421, 51.4)),
        (-76.02, 2.5, None),  # 25
        (-68.926, 3.2, (1.48749, 70.2)),
        (-23.943, 0.2, None),
        (-73.9, 1.0, (1.834, 37.2)),
        (42.207, 5.8, (1.497, 81.5)),
        (-29.482, 0.2, None),  # 30
        (-130.6, 4.1, (1.48749, 70.2)),
        (-36.179, d32, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
