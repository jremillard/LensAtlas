"""US7889432B2/table-6: microscope objective, 15 elements, 5 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11

ROWS = [  # radius (0 is flat), thickness, index
    (8.85307, 3.6, 1.762001),  # 1
    (71.05278, 1.4, 1.618),
    (6.2002, 4.79725, None),
    (-6.41029, 7.30023, 1.56384),
    (16.56623, 5.00015, 1.49782),  # 5
    (-9.25434, 0.14777, None),
    (-14.31749, 0.9001, 1.816),
    (29.13064, 6.00511, 1.433852),
    (-14.56569, 1.00238, None),
    (21.70892, 5.99963, 1.433852),  # 10
    (-12.5892, 0.99996, 1.816),
    (-40.50031, 0.1493, None),
    (22.00861, 7.2994, 1.43425),
    (-17.3481, 0.99973, 1.754999),
    (-33.27978, 0.14729, None),  # 15
    (16.53076, 7.99889, 1.49782),
    (-12.75164, 0.79925, 1.517417),
    (-225.81901, 0.14436, None),
    (6.49147, 3.2991, 1.5924),
    (9.03009, 0.16853, None),  # 20
    (4.37124, 3.6, 1.83481),
    (1.55, 0.8, 1.458504),
    (0.0, 0.6, 1.33255),
    (0.0, 0.17, 1.52439),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
