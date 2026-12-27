"""US12663614B2/example-1: camera lens, 6 elements, 4.303 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.303 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.2396, 0.3753, (1.546, 56.241)),  # 1
    (-4.4483, 0.05, None),
    (2.2768, 0.3054, (1.619, 25.9402)),
    (1.9091, 0.3104, None),
    (0.0, 0.2049, None),  # 5: stop
    (11.4563, 0.6556, (1.546, 56.241)),
    (-3.2842, 0.3742, None),
    (-2.603, 0.45, (1.6773, 19.2373)),
    (-6.8792, 0.5317, None),
    (132.9675, 0.8344, (1.546, 56.241)),  # 10
    (-2.2669, 0.7245, None),
    (2.0456, 0.64, (1.5369, 55.6518)),
    (1.0556, 0.6276, None),
    (0.0, 0.21, (1.5183, 64.1973)),
    (0.0, 0.6362, None),  # 15
]

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
