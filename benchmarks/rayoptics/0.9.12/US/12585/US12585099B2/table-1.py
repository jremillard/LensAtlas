"""US12585099B2/table-1: camera lens, 12 elements, 4.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.01 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -44.73, None),  # 1: stop
    (-25.439, 1.04, (1.755, 52.34)),
    (4.81, 0.0, None),
    (4.81, 2.72, (1.9229, 18.9)),
    (6.69, 19.5, None),  # 5
    (49.28, 8.22, (1.5691, 71.3)),
    (-17.21, 0.0, None),
    (-17.21, 1.0, (1.713, 53.83)),
    (28.9, 0.0, None),
    (28.9, 12.25, (1.5503, 75.5)),  # 10
    (-20.08, 0.29, None),
    (73.26, 8.47, (1.437, 95.1)),
    (-27.716, 0.0, None),
    (-27.716, 1.0, (1.7433, 49.24)),
    (28.9, 0.0, None),  # 15
    (28.9, 6.92, (1.437, 95.1)),
    (-39.7, 0.18, None),
    (32.52, 8.54, (1.4378, 94.52)),
    (-27.716, 0.0, None),
    (-27.716, 1.46, (1.8348, 42.73)),  # 20
    (-86.27, 0.72, None),
    (32.52, 4.93, (1.5928, 68.62)),
    (389.22, 0.2, None),
    (18.189, 5.83, (1.6921, 54.54)),
    (49.28, 15.303, None),  # 25
]

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
    12: 24,
}  # number: front surface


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
