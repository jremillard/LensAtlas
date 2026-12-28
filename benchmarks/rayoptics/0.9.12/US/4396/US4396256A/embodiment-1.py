"""US4396256A/embodiment-1: camera lens, 7 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.7816, 0.0882, (1.77279, 49.4)),  # 1
    (4.0776, 0.0176, None),
    (0.4368, 0.1141, (1.6968, 55.6)),
    (1.1353, 0.0176, None),
    (1.968, 0.0765, (1.7847, 26.1)),  # 5
    (-1.4118, 0.0329, (1.7552, 27.5)),
    (0.2781, 0.1388, None),
    (0.0, 0.0906, None),  # 8: stop
    (-0.3695, 0.0176, (1.58144, 40.8)),
    (0.9389, 0.1024, (1.74443, 49.4)),  # 10
    (-0.4683, 0.0047, None),
    (1.2471, 0.0565, (1.74443, 49.4)),
    (-3.793, 0.5015, None),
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
