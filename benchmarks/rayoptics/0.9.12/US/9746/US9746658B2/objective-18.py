"""US9746658B2/objective-18: microscope objective, 22 elements, 9 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 23.4

ROWS = [  # radius (0 is flat), thickness, index
    (52.0532, 4.558, 1.88306),  # 1
    (7763.5563, 0.1, None),
    (20.5477, 4.983, 1.73806),
    (19.1249, 4.884, None),
    (81.3258, 0.8, 1.75504),  # 5
    (22.5743, 4.288, None),
    (-109.7621, 0.8, 1.61803),
    (38.7296, 32.834, None),
    (48.9189, 6.381, 1.73806),
    (129.8157, 0.8, 1.49702),  # 10
    (30.8961, 9.271, None),
    (-18.1926, 5.69, 1.73806),
    (-68.6319, 9.316, 1.49702),
    (-38.5544, 0.717, None),
    (-187.4254, 21.077, 1.43876),  # 15
    (-29.3182, 4.195, 1.63779),
    (-38.5369, 0.1, None),
    (-787.6851, 13.061, 1.43876),
    (-43.7277, 0.8, 1.75504),
    (-91.9859, 0.1, None),  # 20
    (179.2671, 18.57, 1.43876),
    (-48.4035, 0.802, 1.75504),
    (-161.2978, 4.245, 1.84676),
    (-92.5363, 0.1, None),
    (68.2221, 20.013, 1.43876),  # 25
    (-96.9456, 1.528, 1.63779),
    (58.5812, 18.52, 1.43876),
    (-122.3257, 0.195, None),
    (56.288, 10.229, 1.5691),
    (280.6407, 0.142, None),  # 30
    (30.3807, 24.634, 1.5691),
    (43.6099, 0.376, None),
    (15.8839, 13.886, 1.88306),
    (7.1989, 1.365, 1.51635),
    (0.0, 0.471, 1.51486),  # 35
    (0.0, 0.17, 1.52347),
    (0.0, 0.0, None),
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
print(json.dumps(out))
