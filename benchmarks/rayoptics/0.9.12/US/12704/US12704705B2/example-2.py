"""US12704705B2/example-2: microscope objective, 16 elements, 3 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d5, d8, d15, d26, d27
    1: (7.5294, 2.5, 3.0, 1.0, 0.4962, 1.5),
    2: (7.5295, 1.5, 4.0, 1.0, 0.4964, 1.5),
    3: (7.5198, 2.0, 3.5, 1.07, 0.4766, 1.52),
}


def rows(d5, d8, d15, d26, d27):
    """Radius (0 is flat), thickness, index."""
    return [
        (7.036377, 4.0, 1.808095),  # 1
        (18.73297, 1.2, 1.882997),
        (3.811779, d5, None),
        (0.0, 1.0, 1.740999),
        (-50.0, 1.0, 1.740769),  # 5
        (0.0, d8, None),
        (-5.539968, 1.2, 1.613397),
        (10.092859, 6.0, 1.59522),
        (-7.156434, 0.3, None),
        (327.493179, 4.0, 1.433849),  # 10
        (-7.854974, 1.2, 1.613397),
        (9.616101, 5.0, 1.433849),
        (-22.499656, d15, None),
        (13.49209, 6.0, 1.433849),
        (-15.888563, 1.2, 1.654115),  # 15
        (11.224524, 6.0, 1.59522),
        (-46.482324, 0.3, None),
        (19.625396, 3.0, 1.772499),
        (80.672096, 0.3, None),
        (9.862183, 3.0, 1.882997),  # 20
        (17.250345, 0.3, None),
        (5.775999, 4.0, 1.882997),
        (10.777172, 0.6084, 1.45846),
        (0.0, d26, 1.43906),
        (0.0, d27, 1.59048),  # 25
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
    if position in (1,):  # printed only there
        out[f"f_{position}"] = float(lens.fl_obj)
print(json.dumps(out))
