"""US12585098B2/embodiment-3: microscope objective, 12 elements, 190 mm, NA 0.028. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10.6399

ROWS = [  # radius (0 is flat), thickness, index
    (18.132, 2.19, 1.5168),  # 1
    (-400.0, 0.262, None),
    (25.904, 1.88, 1.5891),
    (-88.266, 0.965, None),
    (-54.987, 1.015, 1.834),  # 5
    (26.302, 1.049, None),
    (0.0, 17.464, None),
    (-37.903, 1.166, 1.804),
    (26.687, 0.867, None),
    (37.518, 2.661, 1.6201),  # 10
    (-9.631, 0.533, None),
    (-9.04, 1.0, 1.816),
    (-20.221, 20.73, None),
    (37.898, 1.188, 1.816),
    (18.221, 12.168, None),  # 15
    (-22.542, 1.057, 1.816),
    (300.598, 3.096, None),
    (22.23, 1.444, 1.4378),
    (26.593, 1.751, None),
    (45.138, 1.017, 1.9538),  # 20
    (28.773, 1.656, None),
    (45.982, 6.409, 1.5174),
    (-22.863, 0.304, None),
    (-97.256, 2.865, 1.6201),
    (-33.202, 21.0, None),  # 25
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
