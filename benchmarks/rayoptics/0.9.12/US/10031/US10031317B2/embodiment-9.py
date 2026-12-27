"""US10031317B2/embodiment-9: miniature camera lens, 3 elements, 4.01 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.01 / 2.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.413, None),  # 1: stop
    (0.991, 0.607, (1.544, 55.9)),
    (-18.211, 0.093, None),
    (-25.135, 0.332, (1.639, 23.5)),
    (1.736, 0.996, None),  # 5
    (-1.561, 0.84, (1.639, 23.5)),
    (-2.788, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.447, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.87841, 5.4633e-02, 3.9878e-01, -1.2901e+00, 2.2213e+00, -1.355e+00, 0.0),
    3: (-60.246, 1.4282e-01, -6.7128e-01, 2.183e+00, -3.3154e+00, 1.7341e+00, 0.0),
    4: (16.867, 2.0406e-01, -7.7997e-01, 3.1152e+00, -6.0933e+00, 4.3801e+00, 0.0),
    5: (-89.899, 2.1413e+00, -1.5365e+01, 9.6148e+01, -3.4796e+02, 6.6267e+02, -4.8431e+02),
    6: (1.7555, -4.7461e-01, 2.5681e+00, -1.6837e+01, 5.5943e+01, -9.6482e+01, 6.5636e+01),
    7: (-6.2658, -2.5285e-01, 2.5871e-01, -6.1344e-01, 8.2196e-01, -5.8296e-01, 1.6299e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
