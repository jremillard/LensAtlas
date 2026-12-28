"""US2799207A/embodiment-1: camera lens, 5 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.347219, 0.07573, (1.62041, 60.3)),  # 1
    (0.904131, 0.00132, None),
    (0.309462, 0.06236, (1.7552, 27.5)),
    (0.215955, 0.1249, None),
    (0.0, 0.12002, None),  # 5: stop
    (-0.228743, 0.01324, (1.71736, 29.5)),
    (1.69089, 0.09492, (1.69067, 54.9)),
    (-0.320794, 0.00132, None),
    (-2.83857, 0.0662, (1.7552, 27.5)),
    (-0.538549, 0.7361, None),  # 10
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
