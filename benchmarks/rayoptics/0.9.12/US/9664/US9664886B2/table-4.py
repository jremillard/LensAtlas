"""US9664886B2/table-4: microscope tube lens, 8 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5331

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 197.606, None),  # 1
    (47.7341, 11.1697, 1.497),
    (-103.5787, 3.3443, None),
    (-95.8974, 4.5224, 1.6516),
    (-4981.427, 1.8525, None),  # 5
    (84.0206, 14.2254, 1.497),
    (152.7909, 6.2341, 1.51633),
    (54.2161, 21.4746, None),
    (-33.2007, 7.938, 1.83481),
    (141.3339, 7.7303, 1.43875),  # 10
    (-43.4424, 14.4918, None),
    (-3446.5792, 5.7559, 1.59522),
    (-101.9063, 0.4627, None),
    (141.6394, 12.183, 1.85026),
    (978.5669, 86.2206, None),  # 15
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
