"""US5745306A/embodiment-2: camera lens, 11 elements, 490 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 490 / 4.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 4.0, (1.5168, 64.1)),  # 1
    (0.0, 1.0, None),
    (187.7545, 15.2, (1.49782, 82.52)),
    (-1311.4956, 1.8, None),
    (212.8668, 14.2, (1.49782, 82.52)),  # 5
    (-652.4568, 1.7, None),
    (-612.9315, 5.9, (1.80218, 44.69)),
    (363.4033, 102.8, None),
    (103.6178, 4.9, (1.65844, 50.84)),
    (58.022, 15.3, (1.49782, 82.52)),  # 10
    (559.6899, 39.9396, None),
    (-4667.8195, 3.0, (1.772789, 49.45)),
    (104.0183, 3.54, None),
    (-158.2754, 4.8, (1.84666, 23.82)),
    (-68.336, 3.0, (1.518601, 69.98)),  # 15
    (94.797, 19.2602, None),
    (0.0, 2.0, None),  # 17: stop
    (215.065, 5.4, (1.518601, 69.98)),
    (-110.5814, 1.479, None),
    (-67.4745, 3.5, (1.80454, 39.61)),  # 20
    (-192.317, 7.4, None),
    (-5088.9661, 5.9, (1.518601, 69.98)),
    (-75.9168, 40.4, None),
    (0.0, 5.0, None),
    (0.0, 2.0, (1.5168, 64.1)),  # 25
    (0.0, 113.7034, None),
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
