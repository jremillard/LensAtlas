"""US10185121B2/embodiment-4: miniature camera lens, 4 elements, 1.058 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.058 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.023, None),  # 1: stop
    (0.840765342, 0.238, (1.544, 56.09)),
    (-7.312105469, 0.108, None),
    (-8.745659121, 0.103, (1.642, 22.46)),
    (5.132048387, 0.086, None),  # 5
    (-0.420830664, 0.216, (1.544, 56.09)),
    (-0.31192765, 0.011, None),
    (0.613893843, 0.238, (1.544, 56.09)),
    (0.387219625, 0.133, None),
    (0.0, 0.09, (1.517, 64.13)),  # 10
    (0.0, 0.357, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-21.41502, 4.382662e+00, -1.135749e+02, 2.681053e+03, -4.84454e+04, 4.802204e+05, -2.058779e+06, 0.0, 0.0, 0.0),
    3: (-0.000002688973, -3.721394e+00, -1.078201e+01, -1.773198e+02, 3.110586e+03, -1.912642e+04, -2.481075e+03, 0.0, 0.0, 0.0),
    4: (-0.03678229, -9.134681e+00, 1.176467e+02, -5.282429e+03, 7.705473e+04, -4.593269e+05, 9.719542e+05, 0.0, 0.0, 0.0),
    5: (-90.0, -1.927431e+00, 3.00706e+01, -6.864788e+02, 3.878909e+03, -6.088404e+02, -3.376491e+04, 0.0, 0.0, 0.0),
    6: (-0.09322651, 1.005624e+01, -7.551706e+01, 2.477008e+03, -4.103152e+04, 3.307119e+05, -1.285007e+06, 1.969606e+06, 0.0, 0.0),
    7: (-3.541675, -6.176924e+00, 2.767743e+01, 5.797746e+02, -1.919075e+04, 3.010528e+05, -2.645229e+06, 1.348202e+07, -3.707071e+07, 4.215308e+07),
    8: (-0.1296261, -2.954707e+00, -3.078835e+01, 4.575379e+02, -3.303547e+03, 1.386004e+04, -3.34063e+04, 3.968931e+04, -8.536754e+03, -1.688076e+04),
    9: (-3.74741, -2.765039e+00, 1.542952e+01, -9.712726e+01, 5.172727e+02, -2.022424e+03, 5.253527e+03, -8.407185e+03, 7.434929e+03, -2.770327e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
