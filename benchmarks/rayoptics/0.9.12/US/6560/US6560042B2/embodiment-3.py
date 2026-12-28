"""US6560042B2/embodiment-3: camera lens, 9 elements, 31.8 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 31.8 / 1.8

ASPHERES = {  # surface: conic constant, A4, A6, A8
    15: (0.0, 1.983e-05, 2.547e-08, 9.113e-13),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.7, 4.68, (1.72916, 54.7)),  # 1
    (-5402.519, 0.1, None),
    (195.22, 1.67, (1.76182, 26.5)),
    (33.385, 3.13, None),
    (93, 1.3, (1.618, 63.4)),  # 5
    (23.44, 12.29, None),
    (38.68, 5.0, (1.801, 35)),
    (-126.23, 5.46, None),
    (-43.081, 1.9, (1.51742, 52.4)),
    (18.044, 9.39, (1.804, 46.6)),  # 10
    (-72.46, 1.2, None),
    (0.0, 6.86, None),  # 12: stop
    (-20.415, 1.6, (1.84666, 23.8)),
    (36.65, 4.74, (1.7275, 40.3)),
    (-48.519, 0.1, None),  # 15
    (1937.471, 4.42, (1.7725, 49.6)),
    (-25.427, 36.9039, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
