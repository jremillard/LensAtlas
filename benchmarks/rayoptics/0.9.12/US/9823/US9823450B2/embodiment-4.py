"""US9823450B2/embodiment-4: camera lens, 5 elements, 2.712 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.712 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.16194394, 3.033, (1.591, 66.52)),  # 1
    (2.204042949, 4.149, None),
    (5.812726679, 0.72, (1.675, 55.68)),
    (-5.012562823, 0.0, None),
    (0.0, 1.79, None),  # 5: stop
    (-6.134754874, 0.498, (1.65, 21.4)),
    (3.980260475, 0.05, None),
    (4.570306869, 2.681, (1.563, 57.96)),
    (-2.447956936, 0.05, None),
    (11.93697901, 1.594, (1.565, 58)),  # 10
    (16.43435637, 0.5, None),
    (0.0, 0.7, (1.517, 64.13)),
    (0.0, 1.393, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (2.177089, -3.468464e-02, -6.596292e-04, 7.62449e-04, -1.914691e-04),
    7: (0.2273836, -2.990485e-02, 4.182255e-03, -5.063976e-04, 1.653376e-05),
    8: (1.039037, -1.195717e-02, 1.279357e-03, -8.69018e-05, 3.042786e-06),
    9: (-1.002461, -4.888592e-04, 7.284707e-06, -2.305995e-05, 1.746632e-05),
    10: (13.61607, 2.31297e-04, -8.562662e-06, -6.952614e-06, -9.701009e-07),
    11: (29.78866, -6.228958e-05, 4.067472e-05, 1.259237e-05, 1.30601e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
