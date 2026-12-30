"""Camera lens, 5 elements, f/3.049. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.032  # no value depends on it
DISTANCE = 12.7  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3589, 1.88815),  # 1
    (0.6676, 0.3596, None),
    (0.0, 0.0431, None),
    (0.0, 0.5975, None),
    (56.6651, 0.5606, 1.88815),  # 5
    (-2.1468, 0.1961, None),
    (0.0, 0.0405, None),
    (0.0, 0.7367, 1.83932),
    (-2.2285, 0.158, None),
    (3.4892, 0.8614, 1.73234),  # 10
    (-0.8879, 0.3015, 1.93429),
    (-3.0066, 0.1233, None),
    (0.0, 0.3511, 1.51564),
    (0.0, 0.1183, None),
    (0.0, 0.6556, 1.51825),  # 15
    (0.0, 0.437, 1.6135),  # 16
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
