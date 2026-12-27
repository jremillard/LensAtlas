"""US9667847B2/embodiment-3: miniature camera lens, 4 elements, 3.83 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.83 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.387, None),  # 1: stop
    (1.193, 0.745, (1.514, 56.8)),
    (-5.456, 0.078, None),
    (3.171, 0.27, (1.65, 21.5)),
    (1.095, 0.994, None),  # 5
    (-10.422, 0.632, (1.65, 21.5)),
    (-2.741, 0.237, None),
    (-1.708, 0.28, (1.514, 56.8)),
    (-100.0, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.122, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4145, 1.6252e-01, 1.9596e-02, -1.5353e-01, 3.1381e-01, -2.5702e-01, 6.4895e-02),
    3: (-8.5216, 1.7049e-02, 1.9898e-01, -6.5993e-01, 1.1023e+00, -1.0246e+00, 3.8561e-01),
    4: (-46.303, -8.6761e-02, 2.5866e-01, -4.6286e-01, 3.9794e-01, 9.0985e-02, -2.5881e-01),
    5: (-1.8036, -1.3472e-01, 3.347e-01, 1.5782e+00, -8.2055e+00, 1.7371e+01, -1.2467e+01),
    6: (-1.2483, -1.4866e-01, -6.2521e-02, -7.2059e-01, 2.4124e+00, -4.0077e+00, 2.4866e+00),
    7: (2.6979, 6.3409e-02, -2.597e-01, -2.3611e-01, 1.2789e+00, -1.5191e+00, 6.0842e-01),
    8: (0.867, 3.1216e-01, -9.6284e-01, 9.029e-01, 4.8141e-01, -1.2385e+00, 5.2527e-01),
    9: (-50.0, 7.6957e-02, -6.6091e-01, 9.4518e-01, -6.9735e-01, 2.553e-01, -3.9932e-02),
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
# From surface 9, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[8:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
