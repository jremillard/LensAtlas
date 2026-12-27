"""US8208205B2/embodiment-8: zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.39 to 5.76. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (6.68, 3.39, 13.78, 11.11, 0.993651),
    2: (12.81, 4.57, 4.33, 16.1, 1.019547),
    3: (18.94, 5.76, 1.0, 21.1, 1.039212),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.330479, -2.45765e-04, 8.37793e-06, -6.65542e-07, 1.51995e-08),
    5: (0.0, -5.6144e-04, -1.79268e-05, -4.34827e-06, 8.95422e-08),
    6: (0.0, -7.6784e-04, 7.64241e-06, 0.0, 0.0),
    10: (0.0, 2.40221e-03, 8.80635e-05, 3.31171e-06, 1.42656e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-25.066, 1.0, (1.864, 40.6)),  # 1: stop
        (7.264, 1.73, None),
        (13.362, 1.5, (1.84666, 23.8)),
        (246.836, d4, None),
        (5.017, 2.0, (1.59201, 67)),  # 5
        (-9.559, 0.23, None),
        (-5.388, 1.05, (1.66672, 48.3)),
        (-5.677, 0.1, None),
        (87.144, 0.5, (1.7552, 27.5)),
        (7.543, d10, None),  # 10
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d12, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
