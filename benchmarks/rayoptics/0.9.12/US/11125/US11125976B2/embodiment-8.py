"""US11125976B2/embodiment-8: wide-angle lens, 4 elements, 1.11 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.11 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.418, 0.291, (1.545, 56.1)),  # 1
    (-2.891, 0.313, None),
    (0.0, 0.09, None),  # 3: stop
    (-7.421, 0.383, (1.534, 55.9)),
    (-1.032, 0.03, None),  # 5
    (0.0, 0.038, None),
    (56.733, 0.634, (1.534, 55.9)),
    (-0.525, 0.03, None),
    (1.804, 0.28, (1.66, 20.4)),
    (0.512, 0.43, None),  # 10
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-35.442, 4.5739e-01, -5.1516e-01, -2.6197e-02, 1.2979e+00, -1.9388e+00, 1.2073e+00, -2.7936e-01),
    2: (-13.222, 2.2457e+00, -9.3603e+00, 2.4008e+01, -2.8996e+00, -1.3971e+02, 3.0632e+02, -2.0667e+02),
    4: (57.105, -1.2382e+00, 1.9293e+01, -6.1358e+02, 8.2032e+03, -5.9296e+04, 1.6889e+05, 0.0),
    5: (-0.75277, 1.7265e+00, -4.1582e+01, 4.3844e+02, -3.2631e+03, 1.4713e+04, -3.6721e+04, 3.842e+04),
    7: (90.0, 2.224e+00, -1.9767e+01, 1.1101e+02, -4.0551e+02, 8.8443e+02, -1.012e+03, 4.6718e+02),
    8: (-3.8207, 7.3711e-01, -1.3319e+01, 8.0746e+01, -2.8887e+02, 6.3147e+02, -7.9607e+02, 4.5232e+02),
    9: (-25.227, 5.9303e-01, -1.7387e+01, 7.7737e+01, -2.0447e+02, 2.833e+02, -1.522e+02, 0.0),
    10: (-2.7518, -1.4458e+00, 2.5002e+00, -2.9337e+00, 1.4427e+00, 5.4619e-01, -8.5798e-01, 2.5131e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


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
