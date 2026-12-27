"""US10634873B2/embodiment-10: miniature camera lens, 4 elements, 2.36 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.36 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.156, None),  # 1: stop
    (1.35, 0.542, (1.584, 28.2)),
    (3.785, 0.328, None),
    (-16.605, 0.278, (1.656, 21.3)),
    (-5.7, 0.249, None),  # 5
    (-1.013, 0.38, (1.582, 30.2)),
    (-0.738, 0.182, None),
    (1.467, 0.418, (1.688, 18.7)),
    (0.769, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.24, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5044, -1.3187e-01, 2.1246e+00, -1.2215e+01, 3.6256e+01, -5.4434e+01, 3.2161e+01, 0.0),
    3: (10.265, 3.4223e-02, -2.0348e+00, 1.0763e+01, -3.4036e+01, 5.0385e+01, -2.5618e+01, -4.8799e+00),
    4: (-90.0, -5.6092e-01, 2.1196e+00, -1.7129e+01, 6.8427e+01, -1.8863e+02, 2.9953e+02, -1.8799e+02),
    5: (-32.215, -1.7913e-01, -9.4201e-01, 6.7388e+00, -2.7628e+01, 5.4795e+01, -4.9509e+01, 1.7088e+01),
    6: (0.095516, 6.6544e-01, -3.3468e+00, 1.2778e+01, -2.971e+01, 4.5635e+01, -3.9054e+01, 1.373e+01),
    7: (-5.5201, -1.2236e+00, 4.0302e+00, -1.1278e+01, 1.9944e+01, -1.8696e+01, 8.552e+00, -1.5038e+00),
    8: (-0.67958, -6.3155e-01, 5.2657e-01, -2.9289e-01, 1.0103e-01, -1.9624e-02, 1.8249e-03, -5.0883e-05),
    9: (-4.3677, -2.9848e-01, 2.8322e-01, -1.8577e-01, 7.8158e-02, -1.9985e-02, 2.7788e-03, -1.5954e-04),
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
