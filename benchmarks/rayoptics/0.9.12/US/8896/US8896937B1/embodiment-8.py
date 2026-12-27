"""US8896937B1/embodiment-8: miniature camera lens, 4 elements, 1.51 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.51 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.031, 0.258, (1.544, 55.9)),  # 1
    (-6.3, -0.014, None),
    (0.0, 0.215, None),  # 3: stop
    (-1.072, 0.2, (1.633, 23.4)),
    (-3.587, 0.053, None),  # 5
    (-1.541, 0.381, (1.544, 55.9)),
    (-0.432, 0.04, None),
    (0.777, 0.21, (1.535, 55.7)),
    (0.35, 0.5, None),
    (0.0, 0.175, (1.517, 64.2)),  # 10
    (0.0, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (2.8929, -3.9221e-01, -1.4526e+01, 2.4728e+02, -2.98e+03, 1.8477e+04, -6.1904e+04, 8.4366e+04),
    2: (-27.069, -5.9912e-01, -3.2788e+01, 9.7816e+02, -1.7928e+04, 1.8115e+05, -9.5446e+05, 2.0654e+06),
    4: (-10.947, -3.3267e+00, 2.8544e+01, -6.0808e+02, 6.4802e+03, -3.2936e+04, 8.1689e+04, -7.9096e+04),
    5: (-89.977, -5.2574e-01, 1.2705e+01, -1.662e+02, 8.5965e+02, -2.024e+03, 2.2393e+03, -9.4231e+02),
    6: (-1.0, 1.9223e+00, 2.5959e+00, -7.7974e+01, 4.1674e+02, -1.0391e+03, 1.2278e+03, -5.4994e+02),
    7: (-5.4451, -2.5244e+00, 1.7396e+01, -7.6435e+01, 2.9758e+02, -6.8425e+02, 7.6459e+02, -3.2256e+02),
    8: (-5.7367, -1.0643e+00, 9.7946e-01, 1.0195e+00, -2.774e+00, 2.4741e+00, -1.0618e+00, 1.69e-01),
    9: (-4.0193, -7.4004e-01, 8.6395e-01, -5.5405e-01, -9.1522e-02, 3.6266e-01, -1.9242e-01, 3.2555e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
