"""Wide-angle projection lens for reflective liquid crystal panels, F/2.5, screen at 845 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.77475e-06, -1.25468e-08, 9.31525e-12, 2.79299e-15, -2.80032e-17),
    14: (0.0, -3.07903e-06, -5.12639e-10, -3.36445e-14, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (51.0762, 5.89, 1.7545),  # 1
    (27.772, 10.26, None),
    (56.287, 2.2, 1.7545),
    (23.4777, 28.17, None),
    (55.2196, 4.49, 1.74799),  # 5
    (159.0913, 10.94, None),
    (0.0, 30.0, None),
    (75.1512, 12.83, 1.75486),
    (-63.717, 8.32, None),
    (-42.6588, 2.2, 1.80851),  # 10
    (281.4816, 0.1, None),
    (128.9753, 10.4, 1.48749),
    (-70.815, 15.58, None),
    (47.7779, 9.59, 1.493),
    (-1120.8501, 1.17, None),  # 15
    (0.0, 41.23, 1.5168),
    (0.0, 16.6, None),  # 17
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
