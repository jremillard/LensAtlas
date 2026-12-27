"""US9170407B2/example-4: zoom lens, 9 elements, 4.56 to 52.65 mm, f/3.6 to 7.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.56, 3.6, 0.33, 15.38, 3.66, 2.64),
    2: (24.81, 5.34, 11.63, 2.92, 5.91, 7.64),
    3: (52.65, 7.19, 14.83, 0.55, 16.87, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (28.225, 1.60727e-05, -3.00104e-08, 1.51936e-10),
    4: (-241.681, 1.87013e-04, -4.1091e-06, 2.21492e-08),
    5: (-0.669692, 8.56979e-04, 2.1172e-05, 2.71143e-07),
    11: (-0.795081, -9.34084e-05, -1.16738e-05, 0.0),
    12: (-14.7464, -3.54316e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.294, 0.65, (1.94595, 18)),  # 1
        (14.192, 3.56, (1.58913, 61.3)),
        (-125.103, d3, None),
        (-57.27, 0.5, (1.88202, 37.2)),
        (6.068, 2.44, None),  # 5
        (-33.0, 0.3, (1.7725, 49.6)),
        (16.427, 0.05, None),
        (9.373, 1.48, (1.95906, 17.5)),
        (30.494, d9, None),
        (0.0, -0.2, None),  # 10: stop
        (4.766, 1.45, (1.59201, 67)),
        (-13.58, 0.1, None),
        (3.878, 1.16, (1.57501, 41.5)),
        (23.811, 0.3, (2.001, 29.1)),
        (3.083, 1.34, None),  # 15
        (0.0, d16, None),
        (10.371, 1.67, (1.60311, 60.6)),
        (57.626, d18, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.04, None),  # 20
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
