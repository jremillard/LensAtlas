"""US8879166B2/embodiment-6: miniature camera lens, 6 elements, 4.45 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.45 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.972, 0.685, (1.566, 61.1)),  # 1
    (13.973, 0.035, None),
    (0.0, 0.132, None),  # 3: stop
    (-4.954, 0.265, (1.65, 21.4)),
    (-20.0, 0.156, None),  # 5
    (2.969, 0.279, (1.65, 21.4)),
    (2.662, 0.26, None),
    (11.724, 0.554, (1.544, 55.9)),
    (-17.578, 0.425, None),
    (-6.177, 0.607, (1.544, 55.9)),  # 10
    (-1.441, 0.232, None),
    (-4.559, 0.758, (1.535, 55.7)),
    (1.741, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.409, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.986, 1.037e-01, -6.5821e-02, 3.6281e-02, -1.5255e-02, -3.8536e-04, 1.0184e-03),
    2: (-1.0, -3.6951e-02, -4.8521e-03, 1.9737e-03, 6.4495e-03, -5.2183e-03, 1.2044e-03),
    4: (-15.482, 3.6097e-02, -2.1927e-02, 3.919e-02, -3.5148e-02, 2.2369e-02, -7.1444e-03),
    5: (-1.0, 3.6759e-02, 9.7551e-04, -1.347e-02, 1.3672e-03, -7.6603e-03, 8.8689e-04),
    6: (3.0, -1.494e-01, 6.9291e-03, -4.0432e-02, 3.3276e-02, -4.0941e-02, 1.8041e-02),
    7: (0.30193, -1.0719e-01, 4.8847e-04, 2.6956e-03, -1.4324e-03, -1.0315e-03, 3.796e-03),
    8: (-1.0, -4.0591e-02, -1.6386e-03, 3.0118e-03, -1.6669e-03, 3.9392e-03, -1.0294e-03),
    9: (0.7323, -3.8236e-02, -1.6766e-02, 1.5516e-03, 1.9172e-03, 7.7495e-05, 2.5274e-04),
    10: (3.0, 5.977e-03, -3.8209e-03, -3.7313e-02, 2.5595e-02, -1.0879e-02, 2.136e-03),
    11: (-5.2011, -4.0899e-02, 4.1827e-02, -3.0146e-02, 7.8065e-03, -2.1073e-04, -1.121e-04),
    12: (0.74867, -4.3803e-02, -2.1488e-03, 6.9975e-03, -1.7421e-03, 1.539e-04, -2.2086e-06),
    13: (-9.1033, -3.981e-02, 1.0186e-02, -2.043e-03, 2.4134e-04, -1.6903e-05, 5.5703e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
