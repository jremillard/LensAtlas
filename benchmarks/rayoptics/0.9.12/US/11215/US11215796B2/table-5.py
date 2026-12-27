"""US11215796B2/table-5: camera lens, 5 elements, 3.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4494, None),  # 1: stop
    (1.4171, 0.6222, (1.5, 81.6)),
    (6.1293, 0.1352, None),
    (6.4985, 0.2, (1.82, 24.1)),
    (3.6556, 0.3879, None),  # 5
    (-16.6572, 0.5265, (1.54, 56.1)),
    (-5.4332, 0.5539, None),
    (7.0915, 0.5315, (1.54, 56.1)),
    (-4.511, 0.5214, None),
    (9.5622, 0.224, (1.54, 55.7)),  # 10
    (1.1582, 0.3309, None),
    (0.0, 0.11, (1.52, 64.2)),
    (0.0, 0.1964, None),
]

CONICS = {
    2: -0.1318,
    3: 32.3832,
    4: 36.1029,
    5: 9.2164,
    6: 72.2586,
    7: 14.1959,
    8: -0.0162,
    9: 0.5055,
    10: -64.7681,
    11: -7.5811,
}  # by surface

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
