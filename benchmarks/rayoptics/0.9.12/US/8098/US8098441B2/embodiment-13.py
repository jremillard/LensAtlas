"""US8098441B2/embodiment-13: camera lens, 5 elements, 1 mm, f/6.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 8.7
STOP = 4
EPD = 1 / 6.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.7278, 0.497, (1.88815, 40.76)),  # 1
    (0.7042, 0.6337, None),
    (14.9842, 0.6213, (1.81078, 40.88)),
    (0.0, 0.0124, None),  # 4: stop
    (0.0, 1.6521, (1.81078, 40.88)),  # 5
    (-1.4337, 0.0621, None),
    (4.6868, 1.1432, (1.73234, 54.68)),
    (-1.4911, 0.3728, (1.93429, 18.9)),
    (-7.1683, 0.74, None),
    (0.0, 1.7, (1.51825, 64.14)),  # 10
    (0.0, 0.007412, None),
]

CONICS = {6: -0.36}  # by surface


def build(distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(build()).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
)
print(json.dumps(out))
