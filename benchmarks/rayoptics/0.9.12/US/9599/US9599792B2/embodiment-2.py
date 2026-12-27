"""US9599792B2/embodiment-2: miniature camera lens, 6 elements, 4.576 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.576 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3154, None),  # 1: stop
    (4.0076, 0.6718, (1.565, 58)),
    (-18.8754, 0.6007, None),
    (-11.2226, 0.4307, (1.565, 58)),
    (-4.8378, 0.1827, None),  # 5
    (-5.8904, 0.5415, (1.565, 58)),
    (-3.4074, 0.1842, None),
    (-1.54, 0.7749, (1.65, 21.4)),
    (-3.3776, 0.1633, None),
    (3.016, 1.1819, (1.565, 54.5)),  # 10
    (-4.4246, 0.5194, None),
    (-6.9055, 0.4359, (1.514, 56.8)),
    (2.2517, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.4626, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.205377, -7.59726e-03, -8.16139e-03, 1.75949e-03, -1.81027e-03, 0.0, 0.0),
    3: (49.999317, -1.75989e-02, -7.73962e-03, -1.93227e-04, -3.02134e-04, 0.0, 0.0),
    4: (49.760527, -2.63592e-03, -9.40957e-03, -2.41494e-03, 1.27018e-03, 0.0, 0.0),
    5: (7.11997, 2.78392e-02, -2.18658e-02, -1.10958e-03, 1.33444e-03, 0.0, 0.0),
    6: (1.22896, 6.66862e-03, -1.4755e-02, 5.0814e-04, -1.97833e-04, 0.0, 0.0),
    7: (0.455917, -3.48702e-02, 8.9964e-03, -2.23088e-03, -1.69705e-04, 0.0, 0.0),
    8: (-0.497205, 4.92595e-02, -4.4699e-03, 7.96647e-04, 2.54373e-04, 0.0, 0.0),
    9: (-0.607712, 2.29633e-03, 1.78339e-03, 2.7902e-05, 5.72852e-05, -1.82854e-07, -2.66849e-08),
    10: (-5.968629, -5.73944e-03, 7.7962e-04, -1.23381e-04, -1.65884e-05, 2.68034e-07, 8.36253e-08),
    11: (-41.523474, 1.28628e-02, -1.10319e-03, -9.63076e-05, -3.16021e-06, -1.17827e-07, -3.44014e-08),
    12: (1.32977, -1.08984e-02, 7.08241e-04, 5.71131e-05, 2.06375e-06, 0.0, 0.0),
    13: (-8.098738, -6.00694e-03, -1.13742e-04, 2.02838e-05, 4.03104e-07, -1.16751e-08, -6.5555e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
