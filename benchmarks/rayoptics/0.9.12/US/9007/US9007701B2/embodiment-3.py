"""Miniature camera lens, 3 elements, 1.66 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -0.0842228, -0.262728, -4.72747, 18.7816, -31.6355, -6.88757, 0.0),
    2: (0.0, 0.0700402, -3.45663, 18.5837, -173.359, 2.91267e-05, 0.0, 0.0),
    4: (-1.0, 0.0260715, 0.700224, -19.0459, 95.6824, 2.91238e-05, 0.0, 0.0),
    5: (-1.0, -0.507009, 2.84436, -15.4971, 32.8485, -25.7895, -0.760273, 0.0),
    7: (-16.6531, 0.0691948, -1.63434, 1.91143, 11.7809, -50.0173, -10.4396, 162.333),
    8: (-1.0, -1.6273, 4.74313, -11.93, 17.5139, -13.9605, 6.03024, 3.0288),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.70125, 0.25, 1.64),  # 1
    (0.43196, 0.243, None),
    (0.0, 0.002, None),
    (2.01121, 0.927, 1.544),
    (-0.58908, -0.115, None),  # 5
    (0.0, 0.155, None),
    (1.06303, 0.25, 1.64),
    (0.59744, 0.7, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.389, None),  # 10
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
