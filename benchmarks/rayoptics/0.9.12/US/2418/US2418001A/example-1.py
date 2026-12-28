"""US2418001A/example-1: camera lens, 4 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.4765, 0.1078, (1.738, 53.5)),  # 1
    (0.0, 0.0843, None),
    (-0.676, 0.0196, (1.651, 33.5)),
    (1.0685, 0.01178, None),
    (0.0, 0.00982, None),  # 5: stop
    (1.602, 0.0127, (1.651, 33.5)),
    (0.5027, 0.098, None),
    (2.001, 0.0735, (1.738, 53.5)),
    (-0.5581, 0.7851, None),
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
print(json.dumps(out))
