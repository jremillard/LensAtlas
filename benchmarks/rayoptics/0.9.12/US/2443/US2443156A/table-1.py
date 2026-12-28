"""US2443156A/table-1: camera lens, 5 elements, 100 mm, f/5.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 100 / 5.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.77, 3.94, (1.697, 56.1)),  # 1
    (-206.8, 5.6, None),
    (0.0, 5.0, None),  # 3: stop
    (-38.56, 3.16, (1.649, 33.8)),
    (-14.46, 1.52, (1.617, 36.6)),  # 5
    (16.59, 2.63, (1.62, 60.3)),
    (29.42, 16.6, None),
    (208.7, 3.95, (1.611, 58.8)),
    (-40.54, 73.7, None),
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
