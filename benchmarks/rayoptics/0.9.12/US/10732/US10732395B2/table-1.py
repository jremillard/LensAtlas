"""Water immersion microscope objective with a moving group, 12.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.63  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.243, 3.88, 1.62033),  # 1
    (71.86, 0.58, None),
    (17.423, 3.36, 1.51872),
    (7.003, 6.15, None),
    (-8.036, 2.91, 1.64133),  # 5
    (16.302, 4.74, 1.53019),
    (-10.949, 0.8, None),
    (37.343, 4.15, 1.49845),
    (-11.192, 1.52, 1.64133),
    (-35.351, 6.53, None),  # 10
    (58.839, 2.7, 1.59447),
    (-21.326, 0.83, None),
    (10.146, 9.38, 1.80811),
    (4.02, 0.86, 1.46008),
    (0.0, 2.5558, 1.33447),  # 15
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
