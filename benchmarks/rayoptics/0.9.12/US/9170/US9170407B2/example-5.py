"""US9170407B2/example-5: zoom lens, 9 elements, 4.62 to 68 mm, f/3.59 to 7.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.62, 3.59, 0.29, 15.7, 3.52, 3.35),
    2: (36.43, 5.54, 14.39, 2.41, 7.44, 8.5),
    3: (68.0, 7.19, 16.47, 0.55, 17.99, 2.99),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (11.1058, 1.82234e-05, -4.44618e-08, 1.50183e-10),
    4: (-116.941, 1.80125e-04, -1.1455e-06, -2.24229e-08),
    5: (-0.355304, 1.27172e-03, -6.65481e-06, 1.53874e-06),
    11: (-1.07727, 1.49726e-04, 4.26719e-06, 0.0),
    12: (-1.56394, 1.48142e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (15.359, 0.65, (2.001, 29.1)),  # 1
        (11.937, 4.4, (1.55332, 71.7)),
        (-97.205, d3, None),
        (-25.618, 0.5, (1.88202, 37.2)),
        (6.529, 2.24, None),  # 5
        (203.305, 0.3, (1.7725, 49.6)),
        (11.956, 0.05, None),
        (7.802, 1.21, (2.10205, 16.8)),
        (13.953, d9, None),
        (0.0, -0.2, None),  # 10: stop
        (4.81, 1.44, (1.59201, 67)),
        (-14.05, 0.1, None),
        (3.952, 1.18, (1.58144, 40.8)),
        (32.181, 0.3, (2.001, 29.1)),
        (3.155, 1.34, None),  # 15
        (0.0, d16, None),
        (11.437, 1.68, (1.60311, 60.6)),
        (186.295, d18, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 1.01, None),  # 20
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
