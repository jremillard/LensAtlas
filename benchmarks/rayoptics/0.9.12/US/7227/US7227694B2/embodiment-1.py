"""Camera lens, 7 elements, 23.937 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (-1.0929581, -8.451916e-06, -0.0002119101, 5.6798983e-06, -7.0157173e-07, 1.3737124e-06, -2.1954871e-08, -2.1846907e-08, -2.1154325e-10),
    8: (-1.1745065, -0.00024270428, 0.00023731586, -5.079552e-06, 1.1618334e-06, 1.8827274e-06, 1.1480476e-08, -2.121393e-08, -4.325905e-10),
    11: (-1.8035202, -0.00016985406, 0.00010612901, 9.1805384e-06, -9.6058596e-07, -3.2069339e-07, 2.3120167e-08, 1.8683996e-09, -4.2183078e-10),
    12: (-0.2529906, 0.00060265826, 0.00040221423, 6.0797677e-05, -3.5940695e-06, -9.738237e-07, 3.9598525e-08, 1.0416038e-08, -6.4297235e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-26.9469, 0.71, 1.6727),  # 1
    (11.5703, 2.819, 1.883),
    (45.7265, 0.1, None),
    (12.4277, 3.186, 1.804),
    (-897.7756, 1.348, None),  # 5
    (0.0, 1.148, None),
    (-94.2361, 1.0, 1.68893),
    (117.2886, 1.456, None),
    (-58.832, 4.493, 1.72916),
    (-10.235, 0.6, None),  # 10
    (-5.9747, 1.315, 1.49023),
    (-7.265, 4.512, None),
    (-9.6408, 1.189, 1.59551),
    (-41.8759, 9.20715, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
