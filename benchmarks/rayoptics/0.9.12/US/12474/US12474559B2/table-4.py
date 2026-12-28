"""US12474559B2/table-4: microscope objective, 15 elements, 5 mm, NA 1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d14
    1: (12.5, 0.81),
    2: (12.5, 0.41),
    3: (12.5, 0.2),
}


def rows(d14):
    """Radius (0 is flat), thickness, index."""
    return [
        (10.034, 3.55, 1.834),  # 1
        (2114.1228, 1.47, 1.59349),
        (6.2365, 5.06, None),
        (-6.4885, 7.98, 1.76684),
        (214.1266, 5.33, 1.456),  # 5
        (-9.8794, 0.2, None),
        (-25.4598, 1.0, 1.73211),
        (33.5297, 4.69, 1.43385),
        (-18.2759, d14, None),
        (21.8423, 7.91, 1.433852),  # 10
        (-13.4781, 1.0, 1.73211),
        (-41.1338, 0.2, None),
        (15.0, 7.94, 1.433852),
        (-26.6111, 1.0, 1.673),
        (541.5427, 0.2, None),  # 15
        (13.4399, 6.08, 1.456),
        (-30.4248, 1.03, 1.61266),
        (191.2221, 0.2, None),
        (6.9675, 2.88, 1.673),
        (7.9258, 0.2, None),  # 20
        (4.8286, 4.5, 2.07141),
        (1.7124, 0.39, 1.458504),
        (0.0, 0.33945, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
