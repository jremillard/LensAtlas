"""US9488818B2/table-1: microscope objective, 12 elements, 1.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.25 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, index at the wavelength
    (-3.4063, 1.63, 1.7231),  # 1: stop
    (-2.9981, 3.02, 1.48914),
    (-7.5673, 11.4, None),
    (-6.8144, 1.2, 1.71616),
    (49.9259, 3.5, 1.43985),  # 5
    (-6.4431, 2.6, None),
    (-219.3625, 1.2, 1.88815),
    (8.6799, 3.5, 1.43985),
    (-15.8532, 0.2, None),
    (84.8967, 1.2, 1.64133),  # 10
    (8.964, 4.0, 1.59447),
    (-35.6488, 0.25, None),
    (11.1549, 6.0, 1.57098),
    (-9.6161, 1.2, 1.80811),
    (-20.9134, 0.2, None),  # 15
    (7.7848, 3.5, 1.43985),
    (-257.5265, 0.2, None),
    (2.453, 3.15, 1.57098),
    (0.0, 0.53, 1.62068),
    (0.0, 0.1772, None),  # 20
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
