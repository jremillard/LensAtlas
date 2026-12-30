# Optical disc objective with movable collimator, 3 elements, NA 0.606

- lens: US5818643A/embodiment-10
- source: US5818643A
- example: Embodiment 10 in text.md
- type: optical disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 2.682 to 3.648
- numerical_aperture: 0.375 to 0.606
- wavelength_um: 0.65
- reading: AI

## Description

An objective for optical discs of different thickness, by Mahk Co., Ltd. from the patent "Optical
objective lens system with variable disk thickness feature". Two lenses, one negative and one
positive, in front of the aspheric objective move along the axis, so that the light is sharp behind
0.5 to 1.2 mm of plastic. The table gives four discs.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 650 nm, the wavelength of the laser.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The entrance pupil diameter in the table is calculated: 2 × focal length × printed numerical
  aperture.

## System

- Object at infinity.
- Stop: 3 behind surface 4, as printed in the patent.
- Aperture: see the table.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d6 | d7 | entrance pupil diameter |
|---|---|---|---|---|---|
| 1 | 2.682 | 9.98 | 2.266 | 0.5 | 3.251 |
| 2 | 2.866 | 8.05 | 2.255 | 0.6 | 3.445 |
| 3 | 3.031 | 6.52 | 2.238 | 0.7 | 3.619 |
| 4 | 3.648 | 2.02 | 2.096 | 1.2 | 2.736 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.927 | 1.5 | 1.58642 | element 1 |
| 2 | 35.306 | d2 | air |  |
| 3 | 52.148 | 2 | 1.58642 | element 2 |
| 4 | -21.302 | 5 | air |  |
| 5 | 2.75 | 3.4 | 1.49936 | element 3, asphere |
| 6 | -7.228 | d6 | air | asphere |
| 7 | infinity | d7 | 1.57747 | disc |
| 8 | infinity | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.759018 | 1.31123E-03 | 2.39974E-05 | -6.00326E-07 | 1.49845E-09 | 1.19194E-09 | -8.33804E-10 | -3.6357E-10 | -9.18546E-11 |
| 6 | -28.9545 | 5.04544E-04 | 1.34683E-06 | -1.10963E-05 | -2.16471E-06 | -2.39574E-07 | 4.79899E-09 | 9.88653E-09 | -5.23731E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.682 | mm | 0.0107 | printed | Embodiment 10 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.006 | printed | Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 2.866 | mm | 0.0115 | printed | Embodiment 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.006 | printed | Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 3.031 | mm | 0.0121 | printed | Embodiment 10 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.006 | printed | Embodiment 10 in text.md |
| f_4 | focal length | position 4 | 3.648 | mm | 0.0146 | printed | Embodiment 10 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 0 | mm | 0.006 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The four positions are discs of 0.5, 0.6, 0.7 and 1.2 mm. The light is focused again by moving the
  first lens along the axis.
- The printed numerical apertures at the disc are 0.606, 0.601, 0.597, 0.375. The diaphragm lies 2
  mm in front of surface 5; the text uses it for the disc of 1.2 mm and the full opening of the
  objective for the others.
- Check with real rays: at the back of the disc all rays of the printed aperture miss the axis by at
  most 0.3 µm, for all four discs.
- The table was read by an AI from the text of the patent and traced before it was taken.
