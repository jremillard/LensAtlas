"""US9864165B2/embodiment-1: miniature camera lens, 5 elements, 5.7 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.7 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.402, None),  # 1: stop
    (1.421, 0.673, (1.544, 55.9)),
    (15.382, 0.2, None),
    (-56.204, 0.36, (1.65, 21.4)),
    (2.634, 0.56, None),  # 5
    (5.479, 0.387, (1.65, 21.4)),
    (226.723, 0.489, None),
    (-4.855, 0.3, (1.535, 55.7)),
    (-13.426, 0.704, None),
    (-2.552, 0.376, (1.535, 55.7)),  # 10
    (-10.336, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.5439, 1.4375e-01, -6.0563e-02, 7.648e-02, -7.3668e-02, 4.0333e-02, -7.906e-03),
    3: (-15.364, -1.14e-01, 2.7274e-01, -4.2547e-01, 4.2317e-01, -2.2949e-01, 5.098e-02),
    4: (-90.0, -1.6725e-01, 5.202e-01, -8.4969e-01, 9.4347e-01, -6.0549e-01, 1.5907e-01),
    5: (5.3973, -8.6043e-02, 3.1738e-01, -3.0109e-01, 2.5742e-01, -1.3847e-01, 6.1861e-03),
    6: (-44.14, -3.6838e-02, 1.8101e-02, 1.6749e-01, -1.1186e-01, 1.9407e-02, 0.0),
    7: (-90.0, -1.0293e-01, 3.9109e-02, 8.8015e-02, 1.7266e-02, -1.8915e-02, 0.0),
    8: (8.329, -1.088e-01, -1.6852e-01, 2.6037e-01, -3.9952e-02, -6.7074e-02, 2.4964e-02),
    9: (82.748, 1.649e-02, -1.2161e-01, 2.0451e-01, -1.2256e-01, 3.1877e-02, -3.2024e-03),
    10: (0.93541, -1.0835e-02, 3.2065e-02, -1.2601e-02, 9.784e-03, -3.5677e-03, 4.5561e-04),
    11: (12.006, -7.8244e-02, 3.4103e-02, -1.1536e-02, 3.0066e-03, -4.6566e-04, 3.5349e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
