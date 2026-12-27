"""US9063322B2/example-4: zoom lens, 12 elements, 5.7 to 57 mm, f/3.14 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d16, d21
    1: (5.7, 3.14, 1.0, 14.051, 2.858, 1.0),
    2: (18.025, 4.57, 9.483, 7.069, 3.243, 5.791),
    3: (57.0, 5.95, 17.19, 0.8, 5.645, 5.967),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -2.7283e-03, -1.3714e-04, 1.0859e-06, -6.7908e-07),
    15: (0.0, -2.1122e-03, -9.7241e-05, 1.5598e-06, -4.9997e-07),
    17: (0.0, -2.7233e-03, -2.7323e-04, 1.3839e-04, -2.7859e-05),
    18: (0.0, -5.7286e-03, -4.1494e-04, 1.8439e-04, -3.6551e-05),
}  # fmt: skip


def rows(d5, d10, d16, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (73.028405, 1.0, (2.00069, 25.46)),  # 1
        (33.121364, 3.5, (1.5924, 68.4)),
        (-62.361005, 0.1, None),
        (20.07157, 2.5, (1.5924, 68.4)),
        (59.34882, d5, None),  # 5
        (-75.253036, 0.6, (1.883, 40.8)),
        (6.680597, 2.071, None),
        (-25.061533, 0.6, (1.883, 40.8)),
        (6.06133, 2.2, (1.84666, 23.78)),
        (-56.426907, d10, None),  # 10
        (5.861177, 2.2, (1.5168, 64.2)),
        (-9.626489, 0.6, (2.00069, 25.46)),
        (-28.796869, 0.2, None),
        (20.860609, 1.0, (1.50957, 56.36)),
        (-12.991012, 1.883, None),  # 15
        (0.0, d16, None),  # 16: stop
        (19.664396, 1.6, (1.50957, 56.36)),
        (-6.743663, 0.4, None),
        (-3.569211, 0.6, (1.883, 40.8)),
        (6.06959, 1.6, (1.59551, 39.22)),  # 20
        (-8.822736, d21, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, 2.5, None),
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
