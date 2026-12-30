"""Wide projection lens for a flat television, 11.195 mm, field 80.8 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.56  # no value depends on it
DISTANCE = 532.006748  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (2.906907, 1.86893e-06, -4.35502e-10),
    2: (-2.302706, 7.35731e-06, -7.23276e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (75.06456, 3.8, 1.492),  # 1
    (30.58247, 11.144823, None),
    (96.60368, 12.0, 1.566707),
    (-75.09012, 2.0, 1.755198),
    (-450.64453, 1.266914, None),  # 5
    (94.89034, 2.6, 1.744),
    (17.75563, 9.911742, None),
    (-38.83772, 8.8, 1.567334),
    (-16.12728, 2.6, 1.744),
    (-163.58055, 1.547785, None),  # 10
    (160.09996, 8.2, 1.623261),
    (-40.58371, 58.504455, None),
    (0.0, 9.857715, None),
    (1629.64737, 2.8, 1.716998),
    (17.76734, 8.655699, 1.755199),  # 15
    (-100.02345, 10.993888, None),
    (268.90957, 7.47383, 1.487489),
    (-20.40146, 2.2, 1.755198),
    (37.06064, 9.103066, 1.487489),
    (-46.75565, 0.1, None),  # 20
    (59.53424, 8.740083, 1.60311),
    (-49.647, 14.0, None),
    (0.0, 1.0, 1.516798),
    (0.0, 1.5, None),
    (0.0, 27.0, 1.647689),  # 25
    (0.0, 27.0, 1.846662),
    (0.0, 0.7, 1.516798),
    (0.0, 2.5, None),
    (0.0, 1.1, 1.516798),
    (0.0, 0.0, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
