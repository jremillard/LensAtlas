"""US9766443B2/fig-3: surgical microscope variable objective, 5 elements, 257.33 to 352.92 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d5, d8
    1: (12.866, 13.0, 199.09),
    2: (17.646, 2.0, 316.77),
}


def rows(d5, d8):
    """Radius (0 is flat), thickness, index."""
    return [
        (79.8, 6.6, 1.4349),  # 1
        (-64.0, 2.0, 1.7254),
        (-133.0, 0.2, None),
        (120.0, 3.0, 1.4349),
        (-470.0, d5, None),  # 5
        (-470.0, 2.0, 1.5001),
        (37.0, 2.8, 1.8017),
        (49.6, d8, None),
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
    out[f"bf_{position}"] = float(lens.bfl)
print(json.dumps(out))
