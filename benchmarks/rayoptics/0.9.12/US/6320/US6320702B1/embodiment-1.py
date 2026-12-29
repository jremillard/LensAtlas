"""US6320702B1/embodiment-1: microscope zoom lens, 14 elements, 1 to 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d1, d2, d3
    1: (0.0610874, 0.03784, 1.46377, 0.03141),
    2: (0.35014, 0.70045, 0.07871, 0.75386),
}


def rows(d1, d2, d3):
    """Radius (0 is flat), thickness, index."""
    return [
        (2.0446, 0.0317, 1.75692),  # 1
        (0.8647, 0.0433, 1.49782),
        (-4.4054, 0.0033, None),
        (0.7334, 0.0417, 1.49782),
        (4.499, d1, None),  # 5
        (0.5963, 0.0417, 1.84666),
        (-0.6547, 0.0167, 1.67),
        (0.2896, 0.0333, None),
        (-0.4185, 0.0233, 1.90265),
        (2.3083, d2, None),  # 10
        (2.7586, 0.0333, 1.60311),
        (-1.2341, 0.0033, None),
        (0.8722, 0.025, 1.7552),
        (0.3979, 0.05, 1.5924),
        (-1.6659, d3, None),  # 15
        (-0.7883, 0.025, 1.7495),
        (18.8294, 0.05, None),
        (7.6728, 0.0417, 1.84666),
        (-0.4489, 0.025, 1.62004),
        (0.8832, 1.0, None),  # 20
        (3.1703, 0.0333, 1.7552),
        (1.7016, 0.05, 1.593189),
        (-3.7548, 3.30337, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = float(lens.fl_obj)
print(json.dumps(out))
