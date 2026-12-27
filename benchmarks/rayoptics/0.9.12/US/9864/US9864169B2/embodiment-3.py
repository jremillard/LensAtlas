"""US9864169B2/embodiment-3: miniature camera lens, 4 elements, 3.452 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.452 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.52515845, 0.3, (1.62, 60.32)),  # 1
    (4.093262432, 10.241, None),
    (6.001165678, 1.2, (1.544, 56.09)),
    (-5.957161161, 0.025, None),
    (0.0, 2.641, None),  # 5: stop
    (-5.265819766, 0.573, (1.642, 22.46)),
    (4.275674312, 0.331, None),
    (4.59616811, 2.5, (1.544, 56.09)),
    (-3.423786719, 2.439, None),
    (0.0, 0.7, (1.517, 64.13)),  # 10
    (0.0, 2.05, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.043291, -3.169419e-04, 2.332845e-05, -1.218823e-05, 1.112953e-06),
    4: (-1.766683, 2.114466e-03, -1.104301e-04, 1.478916e-06, 5.921332e-07),
    6: (0.0, -8.856251e-03, -3.746985e-05, 2.586456e-05, -5.476836e-06),
    7: (0.0, -1.98301e-02, 1.737852e-03, -1.894962e-04, 6.879498e-06),
    8: (-0.08901162, -1.053899e-02, 9.995215e-04, -7.27787e-05, 2.981832e-06),
    9: (-0.4746839, 2.461879e-03, 8.453249e-05, 2.227315e-05, 1.160949e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
