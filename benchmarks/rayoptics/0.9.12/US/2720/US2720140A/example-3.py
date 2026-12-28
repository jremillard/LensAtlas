"""US2720140A/example-3: camera lens, 5 elements, 1 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.494833, 0.07259, (1.66672, 48.4)),  # 1
    (1.54246, 0.00165, None),
    (0.227492, 0.10558, (1.62041, 60.3)),
    (-2.86392, 0.01485, (1.72342, 38)),
    (0.161049, 0.111, None),  # 5
    (0.0, 0.09356, None),  # 6: stop
    (3.50314, 0.07259, (1.70154, 41.1)),
    (-0.171825, 0.06929, (1.6014, 38.3)),
    (-2.48007, 0.5358, None),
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
