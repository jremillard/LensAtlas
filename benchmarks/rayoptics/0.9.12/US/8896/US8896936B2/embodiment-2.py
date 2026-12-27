"""US8896936B2/embodiment-2: miniature camera lens, 5 elements, 4.1 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.1 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.698, 0.721, (1.544, 55.9)),  # 1
    (-14.913, -0.043, None),
    (0.0, 0.123, None),  # 3: stop
    (-1.521, 0.295, (1.634, 23.8)),
    (-3.483, 0.117, None),  # 5
    (1.543, 0.347, (1.544, 55.9)),
    (4.05, 1.073, None),
    (-0.412, 0.251, (1.634, 23.8)),
    (-0.585, 0.05, None),
    (-66.667, 0.974, (1.544, 55.9)),  # 10
    (-4.62, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.69679, -5.2061e-02, -4.8844e-02, -8.8336e-02, -8.2369e-02, 7.0158e-02, 0.0, 0.0),
    2: (0.0, -1.1815e-01, -7.259e-02, 2.9015e-02, 1.2138e-02, -1.0241e-02, 0.0, 0.0),
    4: (-8.7459, 1.7669e-01, 6.851e-02, -8.6056e-02, -8.8545e-03, 6.0732e-02, 1.1652e-02, -4.9166e-02),
    5: (-11.698, 1.0864e-01, 3.3808e-01, -3.3557e-01, -1.4004e-03, 5.7163e-02, 0.0, 0.0),
    6: (-12.478, -5.0217e-02, -2.3626e-02, 2.4444e-02, 1.0214e-01, -5.3418e-02, 0.0, 0.0),
    7: (-29.198, -1.0351e-01, -2.1252e-02, 4.3833e-02, 1.6272e-02, 8.7109e-02, 0.0, 0.0),
    8: (-1.1045, 2.3654e-01, -1.393e-01, -1.1795e-01, 3.3721e-02, 5.6315e-02, 0.0, 0.0),
    9: (-1.1803, 1.7103e-01, 5.9139e-03, -4.8844e-03, -6.8777e-03, 1.0131e-03, 1.2148e-05, 0.0),
    10: (0.0, -6.4772e-02, 1.1928e-02, -1.1672e-03, 2.4407e-04, -1.1024e-05, 0.0, 0.0),
    11: (0.47491, -2.5729e-02, -2.878e-03, 3.2334e-04, 1.5446e-04, -8.8322e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
