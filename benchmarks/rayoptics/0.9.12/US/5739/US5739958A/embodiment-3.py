"""US5739958A/embodiment-3: microscope objective, 12 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (22.7825, 2.5, 1.84666),  # 1
    (-6.2752, 0.9, 1.74),
    (10.8858, 8.7675, None),
    (-3.1662, 3.6439, 1.6134),
    (55.2564, 5.3839, 1.497),  # 5
    (-6.6151, 0.2, None),
    (48.3711, 1.1, 1.883),
    (8.8222, 3.5, 1.43875),
    (-16.7912, 1.1987, None),
    (11.3298, 3.8, 1.43875),  # 10
    (-22.3672, 1.0, 1.52944),
    (11.8605, 3.0, 1.43875),
    (-88.7979, 1.4499, None),
    (10.4821, 4.0, 1.43875),
    (-10.0046, 1.25, 1.6445),  # 15
    (-19.2358, 0.2, None),
    (5.5914, 2.0003, 1.883),
    (11.0439, 3.28, None),
    (0.0, 1.2, 1.52289),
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
