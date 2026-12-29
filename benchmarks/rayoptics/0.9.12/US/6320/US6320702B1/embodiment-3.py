"""US6320702B1/embodiment-3: microscope zoom lens, 14 elements, 1 to 25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d1, d2, d3
    1: (0.0469704, 0.09893, 1.74488, 0.13188),
    2: (0.349895, 1.27111, 0.07839, 0.62619),
}


def rows(d1, d2, d3):
    """Radius (0 is flat), thickness, index."""
    return [
        (2.0491, 0.0317, 1.75692),  # 1
        (1.088, 0.0433, 1.49782),
        (-5.2893, 0.0033, None),
        (0.8982, 0.0417, 1.49782),
        (1.7575, d1, None),  # 5
        (0.5845, 0.0417, 1.84666),
        (-0.6708, 0.0167, 1.67),
        (0.2985, 0.0333, None),
        (-0.4248, 0.0233, 1.90265),
        (1.7259, d2, None),  # 10
        (5.7823, 0.0333, 1.60311),
        (-0.9007, 0.0033, None),
        (0.4959, 0.025, 1.7552),
        (0.2637, 0.05, 1.5924),
        (-1.7586, d3, None),  # 15
        (-0.4844, 0.025, 1.7495),
        (0.9672, 0.05, None),
        (6.3093, 0.0417, 1.84666),
        (-0.2415, 0.025, 1.62004),
        (0.6972, 1.0, None),  # 20
        (3.1703, 0.0333, 1.7552),
        (1.7016, 0.05, 1.593189),
        (-3.7548, 3.29992, None),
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
