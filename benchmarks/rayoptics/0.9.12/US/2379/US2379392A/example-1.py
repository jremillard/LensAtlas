"""US2379392A/example-1: camera lens, 7 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.8081, 0.1086, (1.6135, 53.5)),  # 1
    (6.163, 0.002, None),
    (0.397, 0.1692, (1.6431, 48.3)),
    (7.998, 0.0313, (1.67605, 32.3)),
    (0.2737, 0.112, None),  # 5
    (0.0, 0.0885, None),  # 6: stop
    (-0.3642, 0.0414, (1.608, 38.2)),
    (1.2627, 0.1505, (1.7385, 53.5)),
    (-0.5439, 0.002, None),
    (5.063, 0.0576, (1.7385, 53.5)),  # 10
    (-2.226, 0.002, None),
    (3.367, 0.0495, (1.6135, 59.3)),
    (-2.548, 0.5714, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
