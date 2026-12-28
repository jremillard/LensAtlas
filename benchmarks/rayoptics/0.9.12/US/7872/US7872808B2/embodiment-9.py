"""US7872808B2/embodiment-9: zoom lens, 12 elements, 103 to 293 mm, f/4.6 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d9, d14, d17, d22
    1: (103.0, 4.6, 3.65, 28.64, 3.03, 30.5, 38.783864),
    2: (165.01, 4.84, 31.26, 11.37, 19.35, 22.0, 43.829857),
    3: (293.0, 5.6, 65.2, 0.98, 27.27, 0.99, 55.981932),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-6.71946, 5.52592e-07, 6.3071e-10, -2.89235e-12, 2.9981e-15),
}  # fmt: skip


def rows(d5, d9, d14, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (146.781, 2.7, (1.80518, 25.4)),  # 1
        (93.718, 7.2, (1.497, 81.5)),
        (-249.902, 0.2, None),
        (63.35, 4.4, (1.48749, 70.2)),
        (120.233, d5, None),  # 5
        (-58.541, 1.4, (1.8352, 53)),
        (121.302, 2.06, None),
        (122.463, 3.6, (2.14352, 17.8)),
        (448.95, d9, None),
        (0.0, 3.52, None),  # 10: stop
        (-457.626, 1.6, (1.84666, 23.8)),
        (104.693, 2.6, None),
        (99.072, 5.3, (1.6223, 53.2)),
        (-46.168, d14, None),
        (39.901, 6.5, (1.48749, 70.2)),  # 15
        (-40.538, 1.4, (1.834, 37.2)),
        (-99.552, d17, None),
        (-147.331, 1.1, (1.83481, 42.7)),
        (44.645, 1.15, None),
        (-730.875, 1.1, (1.83481, 42.7)),  # 20
        (22.881, 2.9, (1.76182, 26.5)),
        (-831.9, d22, None),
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
