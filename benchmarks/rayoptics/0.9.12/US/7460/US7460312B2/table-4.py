"""US7460312B2/table-4: zoom lens, 7 elements, 8.12 to 23.02 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d12, d16; F/4 is assumed, no result depends on it
    1: (8.12, 4.0, 15.66, 5.72, 2.92, 0.578402),
    2: (13.7, 4.0, 7.45, 11.69, 2.24, 0.584991),
    3: (23.02, 4.0, 2.52, 20.48, 1.3, 0.564133),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.245e-05, -1.0367e-07, 6.403e-08),
    4: (0.0, -1.8928e-04, -9.7631e-08, 4.2668e-08),
    5: (0.0, -4.0392e-04, 7.0682e-06, -8.2483e-07),
    6: (0.0, 9.3358e-05, 9.8647e-06, -7.8819e-07),
    10: (0.0, -9.6521e-05, 3.2744e-06, -5.2019e-08),
}  # fmt: skip


def rows(d4, d9, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1175.1, 0.7, (1.883, 40.8)),  # 1: stop
        (8.271, 2.0, None),
        (19.124, 1.85, (1.83291, 24.1)),
        (-1033.468, d4, None),
        (6.667, 1.85, (1.69007, 53)),  # 5
        (-27.968, 0.1, None),
        (10.459, 1.81, (1.7725, 49.6)),
        (-8.196, 1.13, (1.8061, 33.3)),
        (4.135, d9, None),
        (35.035, 2.4, (1.688, 55.8)),  # 10
        (-13.762, 0.9, (1.6727, 32.1)),
        (-21.525, d12, None),
        (0.0, 0.9, (1.51633, 64.1)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 15
        (0.0, d16, None),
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
