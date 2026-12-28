"""US20110149118A1/embodiment-1: zoom lens, 12 elements, 18.55 to 53.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d9, d11, d18, d22
    1: (18.55, None, 0.861, 15.335, 4.196, 4.53, 20.963),
    2: (28, None, 9.606, 9.047, 4.585, 3.323, 28.475),
    3: (53.4, None, 23.813, 2.38, 5.838, 1.93, 43.026),
}

ASPHERES = {  # surface: conic constant, A4, A6
    20: (0.0, 7.44814e-05, 4.32792e-07),
}


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.409, 2.0, (1.84666, 23.78)),  # 1
        (35.337, 6.5, (1.6968, 55.46)),
        (312.4, d3, None),
        (79.275, 1.25, (1.713, 53.94)),
        (10.946, 7.1, None),  # 5
        (-61.407, 2.1, (1.6968, 55.46)),
        (23.884, 0.27, None),
        (18, 3.8, (1.80518, 25.46)),
        (63.286, d9, None),
        (37.784, 2.0, (1.60311, 60.69)),  # 10
        (-45.794, d11, None),
        (0.0, 0.1, None),  # 12: stop
        (13.511, 3.35, (1.48749, 70.44)),
        (-37.908, 0.7, (1.84666, 23.78)),
        (95.533, 3.84, None),  # 15
        (-306.745, 1.75, (1.70154, 41.15)),
        (-18.178, 0.55, (1.63854, 55.45)),
        (38.555, d18, None),
        (30.717, 3.25, (1.58313, 59.46)),
        (-27.831, 1.51, None),  # 20
        (-23.23, 1.8, (1.80611, 40.73)),
        (-84.987, d22, None),
        (0.0, 2.24, (1.51633, 64.14)),
        (0.0, 0.1, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
