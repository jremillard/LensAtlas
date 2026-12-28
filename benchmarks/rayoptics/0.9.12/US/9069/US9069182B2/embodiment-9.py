"""US9069182B2/embodiment-9: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.4998

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.0, None),  # 1
    (51.881, 10.4, 1.497),
    (-187.924, 1.0, None),
    (41.824, 9.3, 1.497),
    (291.175, 10.0, 1.788),  # 5
    (33.509, 16.745, None),
    (-30.061, 9.5, 1.53172),
    (-64.037, 47.629, None),
    (60.347, 8.0, 1.8061),
    (144.524, 4.082, None),  # 10
    (-94.659, 5.5, 1.62004),
    (-226.77, 42.844, None),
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
