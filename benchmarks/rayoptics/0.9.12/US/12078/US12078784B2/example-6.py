"""US12078784B2/example-6: camera lens, 5 elements, 2.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.2 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-15.289, 0.283, (1.55, 56.1)),  # 1
    (9.5185, 0.7513, None),
    (0.0, 0.0965, None),  # 3: stop
    (3.3731, 0.5746, (1.55, 56.1)),
    (-3.872, 0.2095, None),  # 5
    (2.1206, 0.2607, (1.67, 20.3)),
    (2.0833, 0.2011, None),
    (100.0, 1.2697, (1.55, 56.1)),
    (-0.943, 0.028, None),
    (4.8533, 0.6908, (1.67, 20.3)),  # 10
    (0.8332, 0.4774, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.1249, None),
]

CONICS = {
    1: -77.9496,
    2: -71.1466,
    4: -23.8633,
    5: 19.3888,
    6: -2.8034,
    7: -3.3657,
    8: -99.0,
    9: -1.1647,
    10: -19.6386,
    11: -3.8583,
}  # by surface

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
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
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
