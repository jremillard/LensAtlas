"""US12736782B2/table-5: camera lens, 8 elements, 2.008 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 700.0
STOP = 9  # not given in the patent
EPD = 2.008 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.909, 0.6, (1.5935, 67)),  # 1
    (3.571, 1.324, None),
    (9.143, 0.403, (1.5447, 55.86)),
    (1.623, 1.504, None),
    (4157.556, 0.896, (1.6393, 23.35)),  # 5
    (-3.355, 0.1, None),
    (-2.152, 0.71, (1.8042, 46.5)),
    (-3.016, 0.1, None),
    (0.0, 0.101, None),  # 9: stop
    (3.594, 1.947, (1.497, 81.61)),  # 10
    (-2.099, 0.1, None),
    (-3.331, 0.4, (1.6393, 23.35)),
    (4.473, 0.169, None),
    (4.164, 2.202, (1.5447, 55.86)),
    (-2.367, 0.68, None),  # 15
    (-3.345, 0.4, (1.8697, 20.02)),
    (-5.477, 0.76, None),
    (0.0, 0.2, (1.5168, 64.1983)),
    (0.0, 1.605, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.34329e-02, -1.09093e-02, 1.02587e-03, -3.6321e-05),
    4: (0.0, 5.78845e-02, -9.81146e-03, 1.04755e-02, -8.19866e-03),
    5: (0.0, -2.13395e-02, 1.61479e-02, -2.36362e-02, 6.46186e-03),
    6: (0.0, -2.55478e-02, 3.07277e-03, -8.5978e-03, 5.25169e-03),
    12: (0.0, -4.93431e-02, 9.95146e-03, -3.50929e-03, -2.65482e-03),
    13: (0.0, -4.72026e-02, 2.24194e-02, -5.89121e-03, 5.0064e-04),
    14: (0.0, -3.81349e-02, 7.25573e-03, -1.0466e-03, -2.66265e-05),
    15: (0.0, 1.13085e-03, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3}  # number: front surface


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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build(ROWS, EPD)).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
