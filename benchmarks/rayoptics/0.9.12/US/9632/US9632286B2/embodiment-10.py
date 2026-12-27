"""US9632286B2/embodiment-10: miniature camera lens, 4 elements, 2.658 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 6000.0
STOP = 1
EPD = 2.658 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.11273, None),  # 1: stop
    (1.4825, 0.59199, (1.544, 56.09)),
    (-24.67361, 0.09375, None),
    (38.0, 0.23375, (1.642, 22.46)),
    (3.64725, 0.31066, None),  # 5
    (-1.59368, 0.34871, (1.544, 56.09)),
    (-1.03902, 0.19246, None),
    (1.43844, 0.52094, (1.544, 56.09)),
    (0.90284, 0.22524, None),
    (0.0, 0.22, (1.517, 64.13)),  # 10
    (0.0, 0.68, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-29.88492, 8.918904e-01, -2.955649e+00, 5.684308e+00, -4.948103e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -3.202807e-01, -2.573616e-02, -2.466543e+00, 1.074251e+01, -1.173838e+01, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -2.814745e-01, -1.284325e+00, 2.343872e+00, 2.762574e+00, -3.529586e+00, -3.22092e+00, 0.0, 0.0, 0.0),
    5: (-0.191248, 6.86796e-02, -7.508017e-01, 1.321314e+00, -4.595466e-01, -5.446124e-01, 2.192041e-01, 0.0, 0.0, 0.0),
    6: (0.0, 5.266193e-01, -1.438232e+00, 4.758004e+00, -9.612162e+00, 1.098041e+01, -5.464336e+00, 0.0, 0.0, 0.0),
    7: (-4.777153, -6.141935e-01, 1.545654e+00, -3.122187e+00, 6.39436e+00, -1.034759e+01, 1.543155e+01, -1.604377e+01, 8.55513e+00, -1.719097e+00),
    8: (0.0, -9.368625e-01, 1.053001e+00, -1.016081e+00, 5.876194e-01, -1.644666e-01, 5.171928e-02, -6.062325e-02, 3.384185e-02, -6.369034e-03),
    9: (-3.628721, -4.053027e-01, 4.311567e-01, -3.13452e-01, 1.078535e-01, 8.585757e-03, -2.134276e-02, 6.928467e-03, -7.665717e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
