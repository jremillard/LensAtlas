"""US6366412B1/embodiment-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (33.25, 5.67, 1.7608),  # 1
    (128.53, 0.73, None),
    (42.84, 6.04, 1.4985),
    (0.0, 0.0, None),
    (0.0, 1.48, 1.658),  # 5
    (25.04, 12.25, None),
    (0.0, 11.28, None),  # 7: stop
    (-16.36, 1.46, 1.658),
    (-148.39, 0.0, None),
    (-148.39, 6.67, 1.4985),  # 10
    (-23.59, 0.34, None),
    (-111.13, 5.52, 1.7992),
    (-34.51, 69.8556, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
