"""US3774991A/example-3: telephoto lens, 5 elements, 800 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 800 / 8

ROWS = [  # radius (0 is flat), thickness, index
    (300, 13.0, 1.48614),  # 1
    (-430, 7.3, None),
    (-382.5, 7.5, 1.61266),
    (310, 1.5, None),
    (292, 10.0, 1.56953),  # 5
    (-1654.4, 190.0, None),
    (0.0, 245.0, None),  # 7: stop
    (-150, 2.0, 1.51885),
    (0.0, 5.0, 1.62399),
    (-233.27, 241.8882, None),  # 10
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
