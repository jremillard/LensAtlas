"""US10884229B2/objective-2: microscope objective, 15 elements, 3 mm, NA 1.417. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.502

ROWS = [  # radius (0 is flat), thickness, index
    (7.9332, 3.1811, 1.738),  # 1
    (102.5151, 2.6773, None),
    (-16.2912, 0.5, 1.7725),
    (4.6559, 2.9026, None),
    (-3.3456, 2.6874, 1.83481),  # 5
    (-25.236, 3.4593, 1.56907),
    (-6.2864, 0.15, None),
    (-191.1484, 2.6156, 1.56907),
    (-11.1111, 0.15, None),
    (55.9822, 0.5, 1.63775),  # 10
    (7.5841, 7.1835, 1.43875),
    (-9.524, 0.5, 1.63775),
    (-38.7158, 0.15, None),
    (12.6497, 5.7755, 1.43875),
    (-14.9689, 0.5, 1.63775),  # 15
    (12.0808, 4.8814, 1.43875),
    (-33.4656, 0.15, None),
    (35.361, 3.4627, 1.56907),
    (-18.9987, 0.15, None),
    (13.9943, 1.7196, 1.56907),  # 20
    (33.5222, 0.15, None),
    (4.0679, 5.2716, 1.83481),
    (1.3089, 0.5525, 1.51633),
    (0.0, 0.1804, 1.51495),
    (0.0, 0.17, 1.52397),  # 25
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
