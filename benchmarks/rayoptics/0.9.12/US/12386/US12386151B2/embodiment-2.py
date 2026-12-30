"""Camera lens, 6 elements, 3.405 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (0.21975, -0.00048682, 0.00011823, -3.4128e-05, 1.3024e-05, -2.7013e-06, 3.4363e-07, -2.5272e-08, 9.8701e-10, -1.5479e-11),
    12: (-31.49, -0.00043575, -1.7547e-05, 5.0023e-05, -1.4111e-05, 2.9721e-06, -4.2549e-07, 3.9803e-08, -2.1207e-09, 4.8905e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (41.791, 0.5, 1.6968),  # 1
    (3.957, 5.013, None),
    (-6.453, 4.0, 1.8348),
    (-9.778, 0.501, None),
    (9.3, 2.668, 1.6477),  # 5
    (-18.785, 2.22, None),
    (7.434, 1.511, 1.6204),
    (-6.519, 0.0, None),
    (-6.519, 0.5, 1.9525),
    (22.115, 1.875, None),  # 10
    (16.615, 1.131, 1.8017),
    (-16.615, 1.0, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.6, None),
    (0.0, 0.4, 1.5168),  # 15
    (0.0, 3.692, None),  # 16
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
